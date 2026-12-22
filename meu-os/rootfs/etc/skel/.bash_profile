[ -f "$HOME/.bashrc" ] && . "$HOME/.bashrc"
export BROWSER=luno-browser

if [ -z "${DISPLAY:-}" ] && [ "$(tty)" = "/dev/tty1" ]; then
    startx > "$HOME/.xsession.log" 2>&1
    echo "A sessão gráfica terminou. Log: ~/.xsession.log"
    echo "Digite startx para voltar."
fi
