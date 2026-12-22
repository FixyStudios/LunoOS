"""Animações do LunoOS: preferências, GTK e compositor picom."""
import configparser, json, os, re, signal, subprocess

ARQ = os.path.expanduser("~/.config/luno/efeitos.json")
PICOM = os.path.expanduser("~/.config/picom/picom.conf")
GTK_INI = os.path.expanduser("~/.config/gtk-3.0/settings.ini")
# nome: (rótulo, fade-delta, passo do fade, duração do Revealer em ms)
VELOCIDADES = {
    "suave": ("Suave (Padrão)", 8, 0.045, 180),
    "rapida": ("Rápida", 6, 0.1, 100),
    "instantanea": ("Instantânea", 1, 1.0, 0),
}

def ler():
    cfg = {"animacoes": True, "velocidade": "suave"}
    try:
        with open(ARQ) as f:
            cfg.update(json.load(f))
    except (OSError, ValueError):
        pass
    if cfg["velocidade"] not in VELOCIDADES:
        cfg["velocidade"] = "suave"
    return cfg

def duracao():
    cfg = ler()
    return VELOCIDADES[cfg["velocidade"]][3] if cfg["animacoes"] else 0

def _substituir(caminho, texto):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho + ".tmp", "w") as f:
        f.write(texto)
    os.replace(caminho + ".tmp", caminho)

def _ajustar_gtk():
    ini = configparser.ConfigParser(interpolation=None)
    ini.optionxform = str
    try:
        ini.read(GTK_INI)
    except configparser.Error:
        pass
    if not ini.has_section("Settings"):
        ini.add_section("Settings")
    ini.set("Settings", "gtk-enable-animations", "1" if duracao() else "0")
    os.makedirs(os.path.dirname(GTK_INI), exist_ok=True)
    with open(GTK_INI, "w") as f:
        ini.write(f, space_around_delimiters=False)

def _ajustar_picom(cfg):
    try:
        with open(PICOM if os.path.exists(PICOM) else "/etc/skel/.config/picom/picom.conf") as f:
            texto = f.read()
    except OSError:
        return
    _, delta, passo, ms = VELOCIDADES[cfg["velocidade"]]
    for chave, valor in (("fading", "true" if ms else "false"), ("fade-delta", delta),
                         ("fade-in-step", passo), ("fade-out-step", passo)):
        texto = re.sub(rf"(?m)^{chave}\s*=.*$", f"{chave} = {valor};", texto)
    _substituir(PICOM, texto)

def _pids():
    r = subprocess.run(["pgrep", "-x", "-u", str(os.getuid()), "picom"],
                       capture_output=True, text=True)
    return [int(p) for p in r.stdout.split()]

def compositor():
    """Liga, recarrega ou desliga o picom conforme a preferência."""
    ligado, pids = ler()["animacoes"], _pids()
    for pid in pids:
        try:
            os.kill(pid, signal.SIGUSR1 if ligado else signal.SIGTERM)
        except OSError:
            pass
    if ligado and not pids:
        try:
            subprocess.Popen(["picom", "--config", PICOM], start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError as erro:
            print(f"Falha ao iniciar o picom: {erro}", flush=True)

def aplicar(**mudancas):
    cfg = {**ler(), **mudancas}
    _substituir(ARQ, json.dumps(cfg))
    _ajustar_gtk()
    _ajustar_picom(cfg)
    compositor()

if __name__ == "__main__":   # usado pelo autostart do Openbox
    aplicar()
