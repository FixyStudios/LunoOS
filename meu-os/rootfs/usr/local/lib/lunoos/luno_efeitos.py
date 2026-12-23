"""Animações e Modo Lite do LunoOS: preferências GTK e compositor picom.

- Preferências do usuário ficam em ~/.config/luno/efeitos.json (ler/aplicar).
- O Modo Lite automático (RAM <= 2048 MB) é aplicado em tempo de execução
  (cfg_efetivo), sem sobrescrever a preferência salva do usuário.
- Assim só existe UM escritor de efeitos.json e picom.conf (sem corrida entre
  scripts de sessão).
"""
import configparser, io, json, os, re, signal, subprocess

ARQ = os.path.expanduser("~/.config/luno/efeitos.json")
PICOM = os.path.expanduser("~/.config/picom/picom.conf")
GTK_INI = os.path.expanduser("~/.config/gtk-3.0/settings.ini")
STATUS = os.path.expanduser("~/.config/luno/sessao.json")

LIMITE_LITE_MB = 2048

# nome: (rótulo, fade-delta, passo do fade, duração do Revealer em ms)
VELOCIDADES = {
    "suave": ("Suave (Padrão)", 8, 0.045, 180),
    "rapida": ("Rápida", 6, 0.1, 100),
    "instantanea": ("Instantânea", 1, 1.0, 0),
}

PICOM_PADRAO = """# LunoOS - picom (xrender para QEMU sem 3D e hardware real).
backend = "xrender";
vsync = false;
fading = true;
fade-delta = 8;
fade-in-step = 0.045;
fade-out-step = 0.045;
corner-radius = 10;
shadow = true;
shadow-radius = 12;
shadow-opacity = 0.28;
shadow-offset-x = -12;
shadow-offset-y = -8;
shadow-exclude = [
    "window_type = 'desktop'", "window_type = 'dock'", "bounding_shaped"
];
inactive-opacity = 1.0;
active-opacity = 1.0;
inactive-opacity-override = false;
detect-client-opacity = true;
opacity-rule = [
    "100:window_type = 'desktop'",
    "100:bounding_shaped"
];
detect-rounded-corners = true;
detect-transient = true;
use-damage = true;
"""


def ram_total_mb():
    """RAM física em MiB lida direto do kernel (sem subprocessos)."""
    try:
        with open("/proc/meminfo", encoding="ascii") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    return int(linha.split()[1]) // 1024
    except (OSError, ValueError, IndexError):
        pass
    return 4096


def em_modo_lite():
    """Modo Lite automático para PCs com até 2 GB de RAM."""
    return ram_total_mb() <= LIMITE_LITE_MB


def ler():
    cfg = {"animacoes": True, "velocidade": "suave"}
    try:
        with open(ARQ, encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            if isinstance(dados.get("animacoes"), bool):
                cfg["animacoes"] = dados["animacoes"]
            if isinstance(dados.get("velocidade"), str):
                cfg["velocidade"] = dados["velocidade"]
    except (OSError, ValueError):
        pass
    if cfg["velocidade"] not in VELOCIDADES:
        cfg["velocidade"] = "suave"
    return cfg


def cfg_efetivo():
    """Configuração efetiva agora: aplica Modo Lite sem apagar a preferência salva."""
    cfg = ler()
    lite = em_modo_lite()
    if lite:
        cfg["animacoes"] = False
        cfg["velocidade"] = "instantanea"
    cfg["modo_lite"] = lite
    return cfg


def duracao():
    cfg = cfg_efetivo()
    return VELOCIDADES[cfg["velocidade"]][3] if cfg["animacoes"] else 0


def _substituir(caminho, texto):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(texto)
    os.replace(tmp, caminho)


def _ajustar_gtk():
    ini = configparser.ConfigParser(interpolation=None)
    ini.optionxform = str
    try:
        ini.read(GTK_INI, encoding="utf-8")
    except configparser.Error:
        pass
    if not ini.has_section("Settings"):
        ini.add_section("Settings")
    ini.set("Settings", "gtk-enable-animations", "1" if duracao() else "0")
    buf = io.StringIO()
    ini.write(buf, space_around_delimiters=False)
    _substituir(GTK_INI, buf.getvalue())


def _definir_chave_picom(texto, chave, valor):
    linha = f"{chave} = {valor};"
    padrao = rf"(?m)^[ \t]*{re.escape(chave)}[ \t]*=.*$"
    if re.search(padrao, texto):
        return re.sub(padrao, linha, texto)
    if not texto.endswith("\n"):
        texto += "\n"
    return texto + linha + "\n"


def _ajustar_picom():
    try:
        base = PICOM if os.path.exists(PICOM) else "/etc/skel/.config/picom/picom.conf"
        with open(base, encoding="utf-8") as f:
            texto = f.read()
    except OSError:
        texto = PICOM_PADRAO
    texto = texto.replace("\r\n", "\n").replace("\r", "\n")
    cfg = cfg_efetivo()
    _, delta, passo, ms = VELOCIDADES[cfg["velocidade"]]
    fade_on = bool(cfg["animacoes"] and ms and not cfg["modo_lite"])
    sombra = "false" if cfg["modo_lite"] else "true"
    for chave, valor in (("fading", "true" if fade_on else "false"),
                         ("fade-delta", delta),
                         ("fade-in-step", passo),
                         ("fade-out-step", passo),
                         ("shadow", sombra)):
        texto = _definir_chave_picom(texto, chave, valor)
    _substituir(PICOM, texto)


def _pids():
    try:
        r = subprocess.run(["pgrep", "-x", "-u", str(os.getuid()), "picom"],
                           capture_output=True, text=True, timeout=3)
        return [int(p) for p in r.stdout.split() if p.isdigit()]
    except (OSError, subprocess.SubprocessError, ValueError):
        return []


def compositor():
    """No Modo Lite (ou animações desligadas) o picom fica desligado, economizando RAM."""
    ligado, pids = cfg_efetivo()["animacoes"], _pids()
    if not ligado:
        for pid in pids:
            try:
                os.kill(pid, signal.SIGTERM)
            except OSError:
                pass
        return
    if pids:
        # Picom recarrega a configuração ao receber SIGUSR1.
        for pid in pids:
            try:
                os.kill(pid, signal.SIGUSR1)
            except OSError:
                pass
        return
    try:
        subprocess.Popen(["picom", "--config", PICOM], start_new_session=True,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError as erro:
        print(f"[luno_efeitos] Falha ao iniciar o picom: {erro}", flush=True)


def _gravar_status(cfg):
    try:
        _substituir(STATUS, json.dumps({
            "ram_mb": ram_total_mb(),
            "modo_lite": bool(cfg.get("modo_lite")),
            "picom": bool(cfg.get("animacoes")),
        }, indent=2) + "\n")
    except OSError:
        pass


def aplicar(**mudancas):
    """Salva escolha explícita do usuário (Luno Settings) e aplica o estado efetivo."""
    cfg = ler()
    if isinstance(mudancas.get("animacoes"), bool):
        cfg["animacoes"] = mudancas["animacoes"]
    if mudancas.get("velocidade") in VELOCIDADES:
        cfg["velocidade"] = mudancas["velocidade"]
    try:
        _substituir(ARQ, json.dumps(cfg, indent=2) + "\n")
    except OSError as erro:
        print(f"[luno_efeitos] Não foi possível salvar efeitos.json: {erro}", flush=True)
    _ajustar_gtk()
    _ajustar_picom()
    efetivo = cfg_efetivo()
    compositor()
    _gravar_status(efetivo)
    return efetivo


def inicializar_sessao():
    """Inicialização na subida da sessão: NÃO sobrescreve efeitos.json do usuário."""
    _ajustar_gtk()
    _ajustar_picom()
    compositor()
    efetivo = cfg_efetivo()
    _gravar_status(efetivo)
    print(f"[luno-efeitos] RAM={ram_total_mb()} MB, modo_lite={efetivo['modo_lite']}, "
          f"picom={'ligado' if efetivo['animacoes'] else 'desligado'}", flush=True)
    return efetivo


if __name__ == "__main__":   # usado pelo luno-otimizar-sessao / autostart
    inicializar_sessao()
