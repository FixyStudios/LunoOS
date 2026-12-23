#!/usr/bin/env bash
# Abre a ISO no QEMU. Uso: ./testar.sh [bios|uefi] [RAM_MB]
# Exemplo para testar o Modo Lite em 1,5 GB: ./testar.sh bios 1536
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ISO="$DIR/lunoos.iso"
MODO="${1:-bios}"
MEMORIA_MB="${2:-4096}"
[[ -f "$ISO" ]] || { echo "ISO não encontrada. Rode: sudo ./build.sh"; exit 1; }
[[ "$MEMORIA_MB" =~ ^[0-9]+$ ]] || { echo "RAM inválida: $MEMORIA_MB (use um número em MB)"; exit 1; }

ARGS=(-m "$MEMORIA_MB" -smp 4 -cdrom "$ISO" -boot d
      -vga virtio -display gtk
      -device qemu-xhci -device usb-tablet
      -nic user,model=virtio-net-pci
      -audiodev pa,id=som -device intel-hda -device hda-duplex,audiodev=som)

if [[ -w /dev/kvm ]]; then
    ARGS+=(-enable-kvm -cpu host)
else
    echo "Aviso: sem acesso ao /dev/kvm, a máquina virtual vai ficar lenta."
fi
if [[ "$MODO" == "uefi" ]]; then
    [[ -r /usr/share/ovmf/OVMF.fd ]] || { echo "OVMF não encontrado. Instale o pacote ovmf no host."; exit 1; }
    ARGS+=(-bios /usr/share/ovmf/OVMF.fd)
fi

exec qemu-system-x86_64 "${ARGS[@]}"
