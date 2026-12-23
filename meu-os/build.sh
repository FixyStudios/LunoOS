#!/usr/bin/env bash
# Gera lunoos.iso (live, BIOS + UEFI) a partir de um Debian mínimo.
# Uso: sudo ./build.sh
set -Eeuo pipefail
umask 022

# ---------- Ajustes ----------
SUITE="trixie"
MIRROR="http://deb.debian.org/debian"
SEC_MIRROR="http://security.debian.org/debian-security"
USUARIO="usuario"
SENHA="lunoos"
NOME_HOST="lunoos"
TECLADO="br"                 # "br" = ABNT2, "us" = americano
FUSO="America/Sao_Paulo"

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORK="/var/tmp/meu-os-build"  # precisa ficar no ext4 do WSL
ROOT="$WORK/rootfs"
ISO="$WORK/iso"
CACHE="/var/cache/meu-os-debs"
SAIDA="$DIR/lunoos.iso"

msg()  { printf '\n\033[1;33m==> %s\033[0m\n' "$*"; }
erro() { printf '\033[1;31mERRO: %s\033[0m\n' "$*" >&2; exit 1; }

desmontar() {
    local m
    for m in dev/pts dev sys proc; do
        if mountpoint -q "$ROOT/$m" 2>/dev/null; then
            umount "$ROOT/$m" || umount -l "$ROOT/$m" || true
        fi
    done
}

no_chroot() {
    env -i HOME=/root TERM="${TERM:-linux}" LC_ALL=C DEBIAN_FRONTEND=noninteractive \
        PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
        chroot "$ROOT" "$@"
}

[[ $EUID -eq 0 ]] || erro "rode com sudo: sudo ./build.sh"
[[ "$(uname -m)" == "x86_64" ]] || erro "este script só gera imagens x86_64"
[[ "$DIR" != /mnt/* ]] || erro "copie a pasta meu-os para o home do WSL (ex: ~/meu-os), não use /mnt/c"
trap desmontar EXIT

msg "1/6 Instalando ferramentas no host"
apt-get update
apt-get install -y debootstrap debian-archive-keyring squashfs-tools xorriso \
    grub-common grub-pc-bin grub-efi-amd64-bin mtools dosfstools python3-cairo

# Ubuntus mais antigos não conhecem o nome "trixie"
[[ -e /usr/share/debootstrap/scripts/$SUITE ]] || ln -s sid "/usr/share/debootstrap/scripts/$SUITE"

msg "2/6 Criando o sistema base (debootstrap)"
desmontar
# Nunca apagar com algo ainda montado: apagaria o /dev do host
if grep -q " $WORK/" /proc/mounts; then
    erro "há montagens em $WORK. Rode 'wsl --shutdown' no Windows e tente de novo."
fi
rm -rf "$WORK"
mkdir -p "$ROOT" "$ISO/live" "$ISO/boot/grub" "$CACHE"
debootstrap --arch=amd64 --variant=minbase --cache-dir="$CACHE" \
    --keyring=/usr/share/keyrings/debian-archive-keyring.gpg \
    "$SUITE" "$ROOT" "$MIRROR"

msg "3/6 Instalando kernel, drivers, áudio e gráficos"
mount -t proc proc "$ROOT/proc"
mount -t sysfs sysfs "$ROOT/sys"
mount --bind /dev "$ROOT/dev"
mount --bind /dev/pts "$ROOT/dev/pts"

cp --remove-destination /etc/resolv.conf "$ROOT/etc/resolv.conf"
printf '#!/bin/sh\nexit 101\n' > "$ROOT/usr/sbin/policy-rc.d"
chmod 755 "$ROOT/usr/sbin/policy-rc.d"

cat > "$ROOT/etc/apt/sources.list" <<LISTA
deb $MIRROR $SUITE main contrib non-free non-free-firmware
deb $MIRROR $SUITE-updates main contrib non-free non-free-firmware
deb $SEC_MIRROR $SUITE-security main contrib non-free non-free-firmware
LISTA

# i386 precisa ser adicionado ANTES do apt-get update dentro do chroot,
# senão wine32:i386 não aparece no solver.
no_chroot dpkg --add-architecture i386
mapfile -t PACOTES < <(sed -e 's/#.*//' -e 's/\r//' "$DIR/config/packages.list" | xargs -n1)
no_chroot apt-get update
no_chroot apt-get -y dist-upgrade
no_chroot apt-get install -y --no-install-recommends "${PACOTES[@]}"

msg "4/6 Aplicando a personalização"
cp -r --preserve=mode "$DIR/rootfs/." "$ROOT/"
# Garante quebras de linha LF em todos os scripts copiados (evita problemas
# com shebang/interpreter em ambientes que checkout com CRLF).
find "$ROOT/usr/local/bin" "$ROOT/usr/local/sbin" "$ROOT/etc/skel/.config/openbox" \
    -type f \( -name '*.sh' -o -name '*.py' -o -name 'autostart' -o -name 'rc.xml' \) \
    -exec sed -i 's/\r$//' {} + 2>/dev/null || true
mkdir -p "$ROOT/etc/xdg"
cp "$DIR/rootfs/etc/skel/.config/mimeapps.list" "$ROOT/etc/xdg/mimeapps.list"
# earlyoom lê /etc/default/earlyoom via EnvironmentFile na unit oficial do Debian.
# (rootfs/etc/default/earlyoom já foi copiado pelo cp -r acima; nada de /etc/earlyoom.conf.)
# Normaliza quebras de linha LF, valida shebang e aplica chmod 755 em TODOS os
# binários de usr/local/bin e usr/local/sbin (não depende de lista manual).
for subpasta in "$ROOT/usr/local/bin" "$ROOT/usr/local/sbin"; do
    while IFS= read -r script; do
        sed -i 's/\r$//' "$script"
        head -n 1 "$script" | grep -q '^#!' || erro "script sem shebang: $script"
    done < <(find "$subpasta" -maxdepth 1 -type f)
done
find "$ROOT/usr/local/bin" "$ROOT/usr/local/sbin" -maxdepth 1 -type f -exec chmod 755 {} +

# Remove restos CRLF de configs/scripts Python/temas e lixo de __pycache__ do repo.
while IFS= read -r alvo; do
    sed -i 's/\r$//' "$alvo"
done < <(find "$ROOT/usr/local/lib/lunoos" "$ROOT/usr/share/themes/LunoOS-Dark" \
    "$ROOT/etc/skel/.config/openbox" "$ROOT/etc/skel/.config/picom" \
    "$ROOT/etc/skel/.config/gtk-3.0" -type f 2>/dev/null)
for cfg_txt in "$ROOT/etc/skel/.xinitrc" "$ROOT/etc/skel/.bash_profile" \
    "$ROOT/etc/default/earlyoom" "$ROOT/etc/default/zramswap" \
    "$ROOT/etc/sysctl.d/99-luno-performance.conf"; do
    if [ -f "$cfg_txt" ]; then
        sed -i 's/\r$//' "$cfg_txt"
    fi
done
find "$ROOT/usr/local" -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
chmod 644 "$ROOT"/usr/local/lib/lunoos/*.py
chmod 644 "$ROOT/etc/default/earlyoom" "$ROOT/etc/default/zramswap" \
    "$ROOT/etc/sysctl.d/99-luno-performance.conf"
chmod 755 "$ROOT/etc/skel/.config/openbox/autostart" "$ROOT/etc/skel/.xinitrc"
chmod 440 "$ROOT/etc/sudoers.d/meu-os"
sed -i "s/@USUARIO@/$USUARIO/g" \
    "$ROOT/etc/systemd/system/getty@tty1.service.d/autologin.conf" \
    "$ROOT/etc/sudoers.d/meu-os"
sed -i "s/@TECLADO@/$TECLADO/g" "$ROOT/etc/X11/xorg.conf.d/00-teclado.conf"

/usr/bin/python3 "$DIR/tools/gerar_cursores.py" "$ROOT/usr/share/icons/meu-os-cursor"

echo "$NOME_HOST" > "$ROOT/etc/hostname"
cat > "$ROOT/etc/hosts" <<HOSTS
127.0.0.1   localhost
127.0.1.1   $NOME_HOST
::1         localhost ip6-localhost ip6-loopback
HOSTS
: > "$ROOT/etc/issue"
: > "$ROOT/etc/issue.net"
: > "$ROOT/etc/motd"

ln -sf "/usr/share/zoneinfo/$FUSO" "$ROOT/etc/localtime"
echo "$FUSO" > "$ROOT/etc/timezone"
echo "pt_BR.UTF-8 UTF-8" > "$ROOT/etc/locale.gen"
no_chroot locale-gen
echo "LANG=pt_BR.UTF-8" > "$ROOT/etc/default/locale"

no_chroot groupadd -f netdev
no_chroot useradd -m -s /bin/bash -G sudo,netdev,audio,video,plugdev "$USUARIO"
echo "$USUARIO:$SENHA" | no_chroot chpasswd

no_chroot systemctl enable NetworkManager.service
no_chroot systemctl enable zramswap.service
# Boot rápido: sem tarefas diárias do apt e sem esperar a rede ficar pronta.
# (ModemManager não é instalado, por causa do --no-install-recommends.)
no_chroot systemctl disable apt-daily.timer apt-daily-upgrade.timer
no_chroot systemctl mask NetworkManager-wait-online.service
no_chroot systemctl --global enable pipewire.socket pipewire-pulse.socket wireplumber.service
no_chroot systemctl set-default multi-user.target
# Atualiza bancos de desktop e MIME para que os .desktop dos apps LunoOS
# apareçam no Menu Iniciar e Controles Rápidos via Gio.AppInfo.
no_chroot update-desktop-database /usr/share/applications
no_chroot update-mime-database /usr/share/mime
no_chroot update-initramfs -u

# Serviço de guarda de memória (earlyoom) em PCs de 1 GB–2 GB.
no_chroot systemctl enable earlyoom.service

# Mascara daemons desnecessários em desktop leve (sem quebrar rede/som/pendrive).
no_chroot systemctl mask ModemManager.service 2>/dev/null || true
no_chroot systemctl mask cups-browsed.service 2>/dev/null || true
no_chroot systemctl mask man-db.timer 2>/dev/null || true
no_chroot systemctl mask e2scrub_all.timer 2>/dev/null || true
no_chroot systemctl mask e2scrub_all.service 2>/dev/null || true

msg "5/6 Limpando e compactando"
no_chroot apt-get clean
rm -rf "$ROOT"/var/lib/apt/lists/*
rm -f "$ROOT/usr/sbin/policy-rc.d" "$ROOT/etc/resolv.conf" "$ROOT/var/lib/dbus/machine-id"
: > "$ROOT/etc/machine-id"
desmontar

KERNEL="$(ls "$ROOT"/boot/vmlinuz-* | sort -V | tail -n1)"
INITRD="$(ls "$ROOT"/boot/initrd.img-* | sort -V | tail -n1)"
cp "$KERNEL" "$ISO/live/vmlinuz"
cp "$INITRD" "$ISO/live/initrd.img"
mksquashfs "$ROOT" "$ISO/live/filesystem.squashfs" -comp zstd -Xcompression-level 19 -noappend -wildcards -e 'boot/*'

msg "6/6 Gerando a ISO"
sed 's/\r//' "$DIR/config/grub.cfg" > "$ISO/boot/grub/grub.cfg"
grub-mkrescue -o "$SAIDA" "$ISO" -- -volid LUNOOS
[[ -n "${SUDO_UID:-}" ]] && chown "$SUDO_UID:$SUDO_GID" "$SAIDA"

msg "Pronto: $SAIDA ($(du -h "$SAIDA" | cut -f1))"
