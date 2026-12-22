import json, os, subprocess, threading
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gio, GLib, Gtk
import luno_efeitos

CFG = os.path.expanduser("~/.config/luno")
CSS = b"""
window, dialog { background: #1b1730; color: #edeaf6; font-family: Cantarell; }
headerbar, notebook header, .lateral, .lateral row { background: #2a2447; color: #edeaf6; }
notebook, notebook > stack, viewport { background-color: #1b1730; }
card, .card { background: #241f3d; border: 1px solid #4a4079; border-radius: 12px; }

button { background: #3a3261; color: #edeaf6; border: 2px solid transparent;
         border-radius: 10px; padding: 10px 18px; min-height: 40px;
         box-shadow: none; text-shadow: none; font-size: 13px; font-weight: 600;
         transition: all 180ms ease; }
button:hover { background: #4a4079; border-color: #6a5a99; }
button:focus { border-color: #f2b134; outline: none; }
button:checked, button.confirmar, button.ativo { background: #f2b134; color: #1b1730; }
button.perigo { background: #5a2b3a; }
button.perigo:hover { background: #7a3b4f; }

entry { background-color: #241f3d; color: #edeaf6; border: 1px solid #4a4079;
        border-radius: 8px; padding: 8px 12px; caret-color: #f2b134; font-size: 13px; }
entry:focus { border-color: #f2b134; }

scale { min-height: 10px; }
scale trough { background: #241f3d; border-radius: 5px; min-height: 10px; border: none; }
scale scale { background: #f2b134; border-radius: 5px; min-height: 10px; }
scale slider { background: #edeaf6; border-radius: 7px; min-width: 14px; min-height: 14px; }

progressbar { background: #241f3d; border: 1px solid #4a4079; border-radius: 8px;
              min-height: 16px; border-color: #4a4079; }
progressbar trough { background: #241f3d; border-radius: 8px; border: none; }
progressbar progress { background: #f2b134; border-radius: 8px; }

notebook header tab label { color: #edeaf6; font-weight: 600; font-size: 13px; }
notebook tab:checked { box-shadow: inset 0 -3px #f2b134; border-radius: 0; }
notebook tab { border-radius: 8px 8px 0 0; margin: 2px 4px 0 4px; }

switch slider { background: #4a4079; border-radius: 14px; min-width: 44px; min-height: 24px; }
switch slider:checked { background: #f2b134; }
switch trough { background: #241f3d; border-radius: 14px; min-height: 24px; }

scrollbar { background: #1b1730; min-width: 10px; border-radius: 5px; }
scrollbar slider { background: #4a4079; border-radius: 5px; min-width: 10px; }
scrollbar slider:hover { background: #f2b134; }

list, treeview.view { background-color: #241f3d; color: #edeaf6; border: 1px solid #4a4079; border-radius: 8px; }
treeview.view:selected, row:selected, .lateral row:selected { background: #f2b134; color: #1b1730; }
entry, switch, switch slider, notebook tab, row, scrollbar slider { transition: all 180ms ease; }
"""

def estilo(nome):
    GLib.set_prgname(nome)
    ajustes = Gtk.Settings.get_default()
    ajustes.set_property("gtk-application-prefer-dark-theme", True)
    ajustes.set_property("gtk-icon-theme-name", "Adwaita")
    p = Gtk.CssProvider()
    p.load_from_data(CSS)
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
    caixa.pack_start(r, False, False, 0)
    return r

def card(caixa, expansivo=True):
    c = Gtk.Frame(shadow_type=Gtk.ShadowType.NONE)
    c.get_style_context().add_class("card")
    miolo = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10, margin=16)
    c.add(miolo)
    caixa.pack_start(c, expansivo, expansivo, 0)
    return miolo
