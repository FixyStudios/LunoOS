#!/usr/bin/env bash
# Abre a ISO no QEMU. Uso: ./testar.sh [bios|uefi]
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ISO="$DIR/lunoos.iso"
[[ -f "$ISO" ]] || { echo "ISO não encontrada. Rode: sudo ./build.sh"; exit 1; }

ARGS=(-m 4096 -smp 4 -cdrom "$ISO" -boot d
      -vga virtio -display gtk
      -device qemu-xhci -device usb-tablet
      -nic user,model=virtio-net-pci
      -audiodev pa,id=som -device intel-hda -device hda-duplex,audiodev=som)

if [[ -w /dev/kvm ]]; then
    ARGS+=(-enable-kvm -cpu host)
else
    echo "Aviso: sem acesso ao /dev/kvm, a máquina virtual vai ficar lenta."
fi
[[ "${1:-bios}" == "uefi" ]] && ARGS+=(-bios /usr/share/ovmf/OVMF.fd)

exec qemu-system-x86_64 "${ARGS[@]}"
