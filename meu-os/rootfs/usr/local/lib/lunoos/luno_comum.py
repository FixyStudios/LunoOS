import json, os, re, subprocess, sys, threading
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gio, GLib, Gtk
import luno_efeitos

CFG = os.path.expanduser("~/.config/luno")

# ---------- Paleta padrão (Mint-Y Dark) ----------
# Base #1e1e24, painéis/cards #272730, hover/seleção #32323e,
# destaque esmeralda #35a854 (hover #3db85f) e bordas sutis de 1px.
PALETA = {
    "base": "#1e1e24",
    "surface": "#272730",
    "surface2": "#32323e",
    "border": "#3a3a46",
    "text": "#eceff4",
    "muted": "#a8a8b8",
    "muted2": "#747488",
    "destaque": "#35a854",
    "destaque_hover": "#3db85f",
    "destaque_texto": "#0b1f14",
    "perigo": "#b84a4a",
    "perigo_hover": "#d05a5a",
}
PALETA_FALLBACK = dict(PALETA)

# Fallback mínimo garantido válido no GTK 3.24 (usado se o tema completo falhar).
CSS_SEGURO = b"""
window, dialog { background-color: #1e1e24; color: #eceff4; }
button { background-color: #272730; color: #eceff4; border: 1px solid #3a3a46; }
entry { background-color: #272730; color: #eceff4; border: 1px solid #3a3a46; }
"""

_HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def _cor_hex(valor):
    """Aceita somente cores hex #RRGGBB (evita injetar CSS quebrado no tema)."""
    if isinstance(valor, str) and _HEX_RE.match(valor.strip()):
        return valor.strip().lower()
    return None


def _carregar_paleta():
    """Monta a paleta a partir de aparencia.json, sempre com fallback seguro."""
    paleta = dict(PALETA_FALLBACK)
    dados = ler("aparencia.json")
    destaque = _cor_hex(dados.get("destaque"))
    if destaque:
        paleta["destaque"] = destaque
    destaque_hover = _cor_hex(dados.get("destaque_hover"))
    if destaque_hover:
        paleta["destaque_hover"] = destaque_hover
    bg = _cor_hex(dados.get("fundo")) or _cor_hex(dados.get("background"))
    if not bg:
        cores = dados.get("cores")
        if isinstance(cores, list) and cores:
            bg = _cor_hex(cores[0])
    if bg:
        paleta["base"] = bg
    return paleta


def _css_global(paleta=None):
    """CSS global estritamente compatível com GTK 3.24.

    Sem variáveis web, sem gap, sem propriedades CSS de navegador, sem transição web e com
    nós de widgets GTK 3 reais (ex.: GtkSwitch usa 'switch' e 'switch slider').
    """
    p = dict(PALETA_FALLBACK)
    if isinstance(paleta, dict):
        for chave, valor in paleta.items():
            if chave in p and _cor_hex(valor):
                p[chave] = _cor_hex(valor)
    return f"""
window, dialog {{
  background-color: {p['base']}; color: {p['text']};
  font-family: "Inter", "Noto Sans", sans-serif; font-size: 13px;
}}
headerbar, notebook header, .lateral {{
  background-color: {p['surface']}; color: {p['text']};
}}
notebook, notebook > stack, viewport {{
  background-color: {p['base']}; color: {p['text']};
}}
.card {{
  background-color: {p['surface']}; border: 1px solid {p['border']};
  border-radius: 8px;
}}
separator.luno-sep {{
  background-color: {p['border']}; border: none; min-height: 1px;
}}

button {{
  background-color: {p['surface']}; color: {p['text']};
  border: 1px solid {p['border']}; border-radius: 6px;
  padding: 6px 14px; min-height: 30px;
  box-shadow: none; text-shadow: none;
  font-size: 13px; font-weight: normal;
}}
button:hover {{
  background-color: {p['surface2']}; color: {p['text']};
  border-color: {p['destaque']}; box-shadow: none;
}}
button:active {{ background-color: {p['surface2']}; }}
button:focus {{ border-color: {p['destaque']}; outline: none; }}
button:checked, button.ativo {{
  background-color: {p['destaque']}; color: {p['destaque_texto']};
  border-color: {p['destaque']};
}}
button:checked:hover, button.ativo:hover {{
  background-color: {p['destaque_hover']}; color: {p['destaque_texto']};
  border-color: {p['destaque_hover']};
}}
button.suggested-action, button.confirmar {{
  background-color: {p['destaque']}; color: {p['destaque_texto']};
  border-color: {p['destaque']};
}}
button.suggested-action:hover, button.confirmar:hover {{
  background-color: {p['destaque_hover']}; color: {p['destaque_texto']};
  border-color: {p['destaque_hover']};
}}
button:disabled {{
  background-color: {p['surface']}; color: {p['muted2']};
  border-color: {p['border']};
}}
button.perigo {{ background-color: {p['perigo']}; border-color: {p['perigo']}; color: #ffffff; }}
button.perigo:hover {{ background-color: {p['perigo_hover']}; border-color: {p['perigo_hover']}; }}
button.plano {{ background-color: transparent; border-color: transparent; box-shadow: none; }}
button.plano:hover {{ background-color: {p['surface2']}; border-color: transparent; }}

button.categoria {{
  background-color: transparent; border-color: transparent;
  border-radius: 6px; padding: 8px 12px; min-height: 32px;
  box-shadow: none; color: {p['text']};
}}
button.categoria:hover {{ background-color: {p['surface2']}; border-color: transparent; }}
button.categoria:checked {{
  background-color: {p['surface2']}; color: {p['text']};
  border-color: transparent; box-shadow: inset 3px 0 {p['destaque']};
}}
button.app-linha {{
  background-color: transparent; border-color: transparent;
  border-radius: 6px; padding: 6px 10px; min-height: 36px;
  box-shadow: none; text-shadow: none;
}}
button.app-linha:hover {{ background-color: {p['surface2']}; border-color: transparent; }}

entry, spinbutton {{
  background-color: {p['surface']}; color: {p['text']};
  border: 1px solid {p['border']}; border-radius: 6px;
  padding: 6px 10px; caret-color: {p['destaque']}; font-size: 13px;
  box-shadow: none;
}}
entry:focus, spinbutton:focus {{ border-color: {p['destaque']}; }}
entry placeholder {{ color: {p['muted2']}; }}
combobox button {{ background-color: {p['surface']}; border: 1px solid {p['border']}; }}

scale {{ min-height: 16px; }}
scale trough {{
  background-color: {p['surface2']}; border-radius: 4px;
  min-height: 6px; border: none;
}}
scale trough highlight {{ background-color: {p['destaque']}; border-radius: 4px; min-height: 6px; }}
scale slider {{
  background-color: {p['text']}; border: 1px solid {p['border']};
  border-radius: 7px; min-width: 14px; min-height: 14px;
}}

progressbar {{ background-color: transparent; border: none; min-height: 10px; }}
progressbar trough {{ background-color: {p['surface2']}; border-radius: 5px; border: none; }}
progressbar progress {{ background-color: {p['destaque']}; border-radius: 5px; }}

notebook tab {{
  background-color: transparent; color: {p['muted']};
  border-radius: 6px 6px 0 0; padding: 6px 12px;
}}
notebook tab:checked {{
  background-color: {p['surface']}; color: {p['text']};
  box-shadow: inset 0 -2px {p['destaque']};
}}
notebook header tab label {{ color: {p['text']}; font-weight: normal; font-size: 13px; }}

/* No GTK 3.24 o nó de fundo do GtkSwitch é 'switch' (não há nó 'trough'). */
switch {{
  background-color: {p['surface2']}; border: 1px solid {p['border']};
  border-radius: 12px; min-width: 40px; min-height: 22px;
}}
switch:checked {{ background-color: {p['destaque']}; border-color: {p['destaque']}; }}
switch slider {{
  background-color: {p['text']}; border-radius: 9px;
  min-width: 16px; min-height: 16px; box-shadow: none;
}}

scrollbar {{ background-color: transparent; min-width: 8px; }}
scrollbar trough {{ background-color: transparent; }}
scrollbar slider {{
  background-color: {p['border']}; border-radius: 4px; min-width: 6px; min-height: 6px;
}}
scrollbar slider:hover {{ background-color: {p['destaque']}; }}

list, treeview.view {{
  background-color: {p['surface']}; color: {p['text']};
  border: 1px solid {p['border']}; border-radius: 6px;
}}
row {{ background-color: transparent; color: {p['text']}; }}
row:hover {{ background-color: {p['surface2']}; }}
treeview.view:selected, row:selected, .lateral row:selected {{
  background-color: {p['destaque']}; color: {p['destaque_texto']};
}}

menu {{
  background-color: {p['surface']}; border: 1px solid {p['border']};
  padding: 4px; border-radius: 6px;
}}
menu menuitem {{
  color: {p['text']}; padding: 6px 14px; border-radius: 4px;
  background-color: transparent;
}}
menu menuitem:hover {{ background-color: {p['surface2']}; color: {p['text']}; }}
menu menuitem:disabled {{ color: {p['muted2']}; }}
menu separator {{ background-color: {p['border']}; min-height: 1px; }}

tooltip {{
  background-color: {p['surface']}; color: {p['text']};
  border: 1px solid {p['border']}; border-radius: 6px;
}}
label {{ color: {p['text']}; background-color: transparent; }}
label.muted, label.subtitulo {{ color: {p['muted']}; }}
label.titulo {{ color: {p['text']}; font-weight: bold; }}
"""


# Compatibilidade: constante CSS em bytes, como nas versões anteriores.
CSS = _css_global().encode("utf-8")


def provedor_css(dados, fallback=None):
    """Cria um Gtk.CssProvider sem NUNCA lançar GLib.Error para o chamador.

    Se o CSS principal tiver qualquer erro de sintaxe/propriedade, registra o
    motivo no stderr e carrega o CSS de fallback seguro.
    """
    fb = CSS_SEGURO if fallback is None else fallback
    if isinstance(fb, str):
        fb = fb.encode("utf-8")
    p = Gtk.CssProvider()
    try:
        bruto = dados.encode("utf-8") if isinstance(dados, str) else bytes(dados)
        p.load_from_data(bruto)
        return p
    except Exception as erro:
        print(f"[luno_comum] CSS principal rejeitado; usando fallback seguro: {erro}",
              file=sys.stderr, flush=True)
    p_fb = Gtk.CssProvider()
    try:
        p_fb.load_from_data(fb)
        return p_fb
    except Exception as erro_fb:
        print(f"[luno_comum] Fallback CSS falhou (seguindo sem CSS extra): {erro_fb}",
              file=sys.stderr, flush=True)
    return Gtk.CssProvider()


def aplicar_css(dados, prioridade=Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION, fallback=None):
    """Carrega CSS com fallback seguro e aplica na tela atual, sem derrubar o app."""
    p = provedor_css(dados, fallback=fallback)
    try:
        tela = Gdk.Screen.get_default()
        if tela is not None:
            Gtk.StyleContext.add_provider_for_screen(tela, p, prioridade)
    except Exception as erro:
        print(f"[luno_comum] Não foi possível registrar provider de CSS: {erro}",
              file=sys.stderr, flush=True)
    return p


def _definir_ajuste(ajustes, nome, valor):
    try:
        if ajustes is not None:
            ajustes.set_property(nome, valor)
    except Exception as erro:
        print(f"[luno_comum] Ajuste GTK '{nome}' ignorado: {erro}",
              file=sys.stderr, flush=True)


def estilo(nome):
    """Inicializa o visual Mint-Y Dark de forma defensiva (nunca aborta o app)."""
    try:
        GLib.set_prgname(nome)
    except Exception:
        pass
    try:
        ajustes = Gtk.Settings.get_default()
    except Exception:
        ajustes = None
    _definir_ajuste(ajustes, "gtk-application-prefer-dark-theme", True)
    _definir_ajuste(ajustes, "gtk-icon-theme-name", "Papirus-Dark")
    _definir_ajuste(ajustes, "gtk-font-name", "Inter 11")
    try:
        anim = luno_efeitos.duracao() > 0
    except Exception:
        anim = False
    _definir_ajuste(ajustes, "gtk-enable-animations", anim)
    aplicar_css(_css_global(_carregar_paleta()), prioridade=600, fallback=CSS_SEGURO)
    seguir_animacoes()


_monitor = None


def seguir_animacoes():
    """Aplica a preferência agora e sempre que o Luno Settings a mudar."""
    global _monitor

    def aplicar(*_):
        try:
            anim = luno_efeitos.duracao() > 0
        except Exception:
            anim = False
        _definir_ajuste(Gtk.Settings.get_default(), "gtk-enable-animations", anim)

    aplicar()
    if _monitor is not None:
        return
    try:
        os.makedirs(os.path.dirname(luno_efeitos.ARQ), exist_ok=True)
        mon = Gio.File.new_for_path(luno_efeitos.ARQ).monitor_file(
            Gio.FileMonitorFlags.WATCH_MOVES, None)
        mon.connect("changed", aplicar)
        _monitor = mon
    except Exception as erro:
        print(f"[luno_comum] Monitor de animações indisponível: {erro}",
              file=sys.stderr, flush=True)


def revelador(filho, tipo=Gtk.RevealerTransitionType.CROSSFADE):
    """Envolve um painel para que ele surja suavemente sempre que aparecer."""
    r = Gtk.Revealer(transition_type=tipo)
    r.add(filho)
    def mostrar(w):
        try:
            w.set_transition_duration(luno_efeitos.duracao())
        except Exception:
            w.set_transition_duration(0)
        w.set_reveal_child(True)
        return False
    r.connect("map", lambda w: GLib.idle_add(mostrar, w))
    r.connect("unmap", lambda w: w.set_reveal_child(False))
    return r


def ler(nome):
    try:
        with open(os.path.join(CFG, nome), encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except (OSError, ValueError):
        return {}


def gravar(nome, **dados):
    try:
        os.makedirs(CFG, exist_ok=True)
        novo = {**ler(nome), **dados}
        caminho = os.path.join(CFG, nome)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(novo, f)
        os.replace(tmp, caminho)
        return True
    except (OSError, TypeError, ValueError) as erro:
        print(f"[luno_comum] Falha ao gravar {nome}: {erro}", file=sys.stderr, flush=True)
        return False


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
        try:
            resultado = funcao()
        except Exception as e:
            resultado = None
            print(f"[luno_comum] Tarefa em fundo falhou: {e}", file=sys.stderr, flush=True)
        GLib.idle_add(depois, resultado)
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
    s.get_style_context().add_class("luno-sep")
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
