import json, os, subprocess, threading
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk

CFG = os.path.expanduser("~/.config/luno")
CSS = b"""
window, dialog, notebook stack { background: #1b1730; color: #edeaf6; font-family: Cantarell; }
headerbar, notebook header, .lateral, .lateral row { background: #2a2447; color: #edeaf6; }
button { background: #3a3261; color: #edeaf6; border-color: #4a4079; box-shadow: none; text-shadow: none; }
button:hover { background: #4a4079; }
entry, treeview.view, list { background-color: #241f3d; color: #edeaf6; }
treeview.view:selected, row:selected, .lateral row:selected { background: #f2b134; color: #1b1730; }
notebook header tab label { color: #edeaf6; }
notebook tab:checked { box-shadow: inset 0 -3px #f2b134; }
"""

def estilo(nome):
    GLib.set_prgname(nome)
    ajustes = Gtk.Settings.get_default()
    ajustes.set_property("gtk-application-prefer-dark-theme", True)
    ajustes.set_property("gtk-icon-theme-name", "Adwaita")
    p = Gtk.CssProvider()
    p.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), p, 600)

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
