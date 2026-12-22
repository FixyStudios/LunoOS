#!/bin/sh
export XCURSOR_THEME=meu-os-cursor
XCURSOR_SIZE=$(sed -n 's/.*"tamanho": *\([0-9]*\).*/\1/p' "$HOME/.config/luno/ponteiro.json" 2>/dev/null)
export XCURSOR_SIZE="${XCURSOR_SIZE:-24}"
[ -f "$HOME/.Xresources" ] && xrdb -merge "$HOME/.Xresources"
echo "Xcursor.size: $XCURSOR_SIZE" | xrdb -merge
export BROWSER=luno-browser
exec openbox-session
