import json, os, subprocess, threading
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gio, GLib, Gtk
import luno_efeitos

CFG = os.path.expanduser("~/.config/luno")

# ---------- Paleta padrão (Mint-Y Dark / Modern Flat) ----------
# Fundo base / superfície elevada / superfície elevada 2 / borda sutil.
# A cor de destaque pode ser sobrescrita em ~/.config/luno/aparencia.json.
PALETA = {
    "base": "#1e1e24",
    "surface": "#252d3e",
    "surface2": "#2d2d37",
    "border": "rgba(255,255,255,0.08)",
    "text": "#eceff4",
    "muted": "#a0a0b0",
    "muted2": "#6f7385",
    "destaque": "#35a854",
    "destaque_texto": "#0b1f14",
    "perigo": "#b85c5c",
    "perigo_hover": "#d07272",
}
PALETA_FALLBACK = dict(PALETA)


def _carregar_paleta():
    """Lê a cor de destaque (e opcionais) de aparencia.json, com fallback.

    Compatível com o luno-settings, que grava a lista "cores" (fundo em
    degradê) e a cor de destaque "destaque".
    """
    paleta = dict(PALETA_FALLBACK)
    dados = ler("aparencia.json")
    destaque = dados.get("destaque")
    if isinstance(destaque, str) and destaque.strip().startswith("#"):
        paleta["destaque"] = destaque.strip()
    # Fundo: aceita "fundo"/"background" (hex) ou "cores" (lista de degradê).
    bg = dados.get("fundo") or dados.get("background")
    if not (isinstance(bg, str) and bg.strip().startswith("#")):
        cores = dados.get("cores")
        if isinstance(cores, list) and cores and isinstance(cores[0], str):
            bg = cores[0]
    if isinstance(bg, str) and bg.strip().startswith("#"):
        paleta["base"] = bg.strip()
    return paleta


def _css_global(destaque=None):
    """CSS global GTK 3 com estética Modern Flat inspirada no Mint-Y Dark.

    Os placeholders {destaque} e {destaque_texto} são substituídos pela cor
    de destaque configurável (esmeralda #35a854 por padrão). As demais cores
    usam a paleta constante acima.
    """
    dk = destaque or PALETA_FALLBACK["destaque"]
    dt = PALETA_FALLBACK["destaque_texto"]
    return f"""
window, dialog {{ background: {PALETA_FALLBACK['base']}; color: {PALETA_FALLBACK['text']};
  font-family: Inter, Cantarell, "DejaVu Sans", sans-serif; font-size: 13px; }}
headerbar, notebook header, .lateral, .lateral row {{ background: {PALETA_FALLBACK['surface']};
  color: {PALETA_FALLBACK['text']}; }}
notebook, notebook > stack, viewport {{ background-color: {PALETA_FALLBACK['base']}; }}
card, .card {{ background: {PALETA_FALLBACK['surface2']}; border: 1px solid {PALETA_FALLBACK['border']};
  border-radius: 12px; }}

button {{ background: {PALETA_FALLBACK['surface2']}; color: {PALETA_FALLBACK['text']};
  border: 1px solid {PALETA_FALLBACK['border']}; border-radius: 8px; padding: 8px 16px;
  min-height: 36px; box-shadow: none; text-shadow: none; font-size: 13px;
  font-weight: 600; }}
button:hover {{ background: {PALETA_FALLBACK['destaque']}; color: {dt};
  border-color: {PALETA_FALLBACK['destaque']}; }}
button:focus {{ border-color: {dk}; outline: none; }}
button:checked, button.confirmar, button.ativo {{ background: {dk}; color: {dt}; }}
button.perigo {{ background: {PALETA_FALLBACK['perigo']}; border-color: {PALETA_FALLBACK['perigo']};
  color: #fff; }}
button.perigo:hover {{ background: {PALETA_FALLBACK['perigo_hover']}; }}

entry, spinbutton, combobox, spinbutton.titlebutton {{
  background-color: {PALETA_FALLBACK['surface']}; color: {PALETA_FALLBACK['text']};
  border: 1px solid {PALETA_FALLBACK['border']}; border-radius: 8px;
  padding: 8px 12px; caret-color: {dk}; font-size: 13px; }}
entry:focus, spinbutton:focus {{ border-color: {dk}; }}
entry placeholder {{ color: {PALETA_FALLBACK['muted2']}; }}

scale {{ min-height: 10px; }}
scale trough {{ background: {PALETA_FALLBACK['surface2']}; border-radius: 5px;
  min-height: 10px; border: none; }}
scale scale {{ background: {dk}; border-radius: 5px; min-height: 10px; }}
scale slider {{ background: {PALETA_FALLBACK['text']}; border-radius: 7px;
  min-width: 14px; min-height: 14px; }}

progressbar {{ background: {PALETA_FALLBACK['surface']}; border: 1px solid {PALETA_FALLBACK['border']};
  border-radius: 8px; min-height: 16px; }}
progressbar trough {{ background: {PALETA_FALLBACK['surface2']}; border-radius: 8px; border: none; }}
progressbar progress {{ background: {dk}; border-radius: 8px; }}

notebook header tab label {{ color: {PALETA_FALLBACK['text']}; font-weight: 600; font-size: 13px; }}
notebook tab:checked {{ box-shadow: inset 0 -3px {dk}; border-radius: 0; }}
notebook tab {{ border-radius: 8px 8px 0 0; margin: 2px 4px 0 4px; }}

switch slider {{ background: {PALETA_FALLBACK['muted2']}; border-radius: 14px;
  min-width: 44px; min-height: 24px; }}
switch slider:checked {{ background: {dk}; }}
switch trough {{ background: {PALETA_FALLBACK['surface2']}; border-radius: 14px;
  min-height: 24px; }}

scrollbar {{ background: transparent; min-width: 4px; border-radius: 4px; }}
scrollbar slider {{ background: {PALETA_FALLBACK['muted2']}; border-radius: 4px;
  min-width: 4px; min-height: 4px; opacity: 0.6; }}
scrollbar slider:hover {{ background: {dk}; opacity: 1; }}

list, treeview.view {{ background-color: {PALETA_FALLBACK['surface']}; color: {PALETA_FALLBACK['text']};
  border: 1px solid {PALETA_FALLBACK['border']}; border-radius: 8px; }}
treeview.view:selected, row:selected, .lateral row:selected {{ background: {dk}; color: {dt}; }}
treeview.view row:hover {{ background: {PALETA_FALLBACK['surface2']}; }}
treeview.view:selected row:hover {{ background: {dk}; }}
treeview.view:selected, treeview.view:selected row {{ color: {dt}; }}

label {{ color: {PALETA_FALLBACK['text']}; }}
label.muted, label.subtitulo {{ color: {PALETA_FALLBACK['muted']}; }}
label.titulo {{ color: {PALETA_FALLBACK['text']}; font-weight: 700; }}
"""

# CSS fallback estático (para compatibilidade quando algum app usa a constante CSS)
CSS = _css_global()


def estilo(nome):
    GLib.set_prgname(nome)
    ajustes = Gtk.Settings.get_default()
    ajustes.set_property("gtk-application-prefer-dark-theme", True)
    ajustes.set_property("gtk-icon-theme-name", "Papirus-Dark")
    ajustes.set_property("gtk-font-name", "Inter 11")
    ajustes.set_property("gtk-enable-animations",
                        luno_efeitos.duracao() > 0)
    p = Gtk.CssProvider()
    css_dados = _css_global(_carregar_paleta()["destaque"]).encode("utf-8")
    try:
        p.load_from_data(css_dados)
    except GLib.Error:
        # Fallback seguro: CSS mínimo válido no GTK 3.24+ (sem transições).
        p.load_from_data(b"""
window, dialog { background: #1e1e24; color: #eceff4; font-size: 13px; }
button { background: #2d2d37; color: #eceff4; border: 1px solid rgba(255,255,255,0.08); border-radius: 8px; min-height: 36px; }
""")
    Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), p, 600)
    seguir_animacoes()


_monitor = None

def seguir_animacoes():
    """Aplica a preferência agora e sempre que o Luno Settings a mudar."""
    global _monitor
    def aplicar(*_):
        Gtk.Settings.get_default().set_property("gtk-enable-animations",
                                                luno_efeitos.duracao() > 0)
    aplicar()
    _monitor = Gio.File.new_for_path(luno_efeitos.ARQ).monitor_file(
        Gio.FileMonitorFlags.WATCH_MOVES, None)
    _monitor.connect("changed", aplicar)


def revelador(filho, tipo=Gtk.RevealerTransitionType.CROSSFADE):
    """Envolve um painel para que ele surja suavemente sempre que aparecer."""
    r = Gtk.Revealer(transition_type=tipo)
    r.add(filho)
    def mostrar(w):
        w.set_transition_duration(luno_efeitos.duracao())
        w.set_reveal_child(True)
        return False
    r.connect("map", lambda w: GLib.idle_add(mostrar, w))
    r.connect("unmap", lambda w: w.set_reveal_child(False))
    return r


def ler(nome):
    try:
        with open(os.path.join(CFG, nome)) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def gravar(nome, **dados):
    os.makedirs(CFG, exist_ok=True)
    novo = {**ler(nome), **dados}
    with open(os.path.join(CFG, nome + ".tmp"), "w") as f:
        json.dump(novo, f)
    os.replace(f.name, os.path.join(CFG, nome))


def rodar(*cmd, t=30):
    """Retorna (ok, saída ou erro)."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=t,
                           env={**os.environ, "LC_ALL": "C.UTF-8"})
        return r.returncode == 0, (r.stdout if r.returncode == 0 else r.stderr).strip()
    except (OSError, subprocess.SubprocessError) as e:
        return False, str(e)


def em_fundo(funcao, depois):
    def alvo():
        GLib.idle_add(depois, funcao())
    threading.Thread(target=alvo, daemon=True).start()


def aviso(pai, texto, confirmar=False):
    d = Gtk.MessageDialog(transient_for=pai, modal=True, text=texto,
        buttons=Gtk.ButtonsType.OK_CANCEL if confirmar else Gtk.ButtonsType.OK)
    r = d.run()
    d.destroy()
    return r == Gtk.ResponseType.OK


def perguntar(pai, titulo, valor="", segredo=False):
    d = Gtk.Dialog(title=titulo, transient_for=pai, modal=True)
    d.add_buttons("Cancelar", Gtk.ResponseType.CANCEL, "OK", Gtk.ResponseType.OK)
    d.set_default_response(Gtk.ResponseType.OK)
    e = Gtk.Entry(text=valor, visibility=not segredo, activates_default=True, margin=12, width_chars=32)
    d.get_content_area().add(e)
    d.show_all()
    texto = e.get_text() if d.run() == Gtk.ResponseType.OK else None
    d.destroy()
    return texto


def botao(caixa, texto, acao):
    b = Gtk.Button(label=texto)
    b.connect("clicked", lambda _: acao())
    caixa.pack_start(b, False, False, 0)
    return b


def separador(pai):
    s = Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
    s.get_style_context().add_class("card")
    pai.pack_start(s, False, False, 6)
    return s


def secao(caixa, texto):
    r = Gtk.Label(label=texto.upper(), xalign=0)
    r.get_style_context().add_class("titulo")
    r.get_style_context().add_class("muted")
    caixa.pack_start(r, False, False, 0)
    return r


def card(caixa, expansivo=True):
    c = Gtk.Frame(shadow_type=Gtk.ShadowType.NONE)
    c.get_style_context().add_class("card")
    miolo = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10, margin=16)
    c.add(miolo)
    caixa.pack_start(c, expansivo, expansivo, 0)
    return miolo
