# 🐧 LunoOS — Home

Bem-vindo à documentação do **LunoOS**, uma distribuição Linux customizada, leve e moderna,
gerada via GitHub Actions (`meu-os/build.sh`) e disponível como `lunoos.iso` na aba
**Releases** (tag `latest`).

LunoOS usa **Python 3 + GTK 3 + Openbox** (com WebKit2GTK nativo no Luno Browser) — sem
Electron, sem Node.js. Feito para leigos (interface limpa, sem terminal) e para
desenvolvedores (consumo baixo, tiling, ferramentas dev nativas).

---

## 📖 Navegação

| Documento | Para quem | Conteúdo |
|-----------|----------|----------|
| [Guia do Usuário](./Guia-Usuario.md) | Iniciantes | Dock, ponteiro, papéis de parede, som, Wi-Fi e apps |
| [Modo Dev e Atalhos](./Modo-Dev-e-Atalhos.md) | Desenvolvedores | Luno Code/Terminal, modo dev, atalhos, estrutura `meu-os/` |
| [Roadmap](./Roadmap.md) | Todos | Plano das 16 etapas e status |

---

## ⚡ Início rápido

1. Baixe `lunoos.iso` em **Releases** → `https://github.com/FixyStudios/LunoOS/releases`
2. Grave em pendrive ou teste no QEMU:
   ```bash
   qemu-system-x86_64 -m 2048 -cdrom lunoos.iso \
     -device usb-tablet -device intel-hda -device hda-duplex
   ```
3. Acesse `Super+Enter` (terminal), o **Navegador** na dock ou `Ctrl+Shift+Esc` (Luno Tasks).

---

## 🧩 Componentes

- **Shell** (`meu-shell`): dock flutuante com ícones temáticos (Adwaita/Papirus), relógio, badge compacto de rede/som, papel de parede.
- **Openbox**: tema escuro `LunoOS-Dark` (barras de título `#1b1730`/`#2a2447`) e margem inferior de 78 px reservada para a dock.
- **Ponteiro** (`luno-ponteiro`): anel de localização, Hot Corners, Menu Iniciar, Controles Rápidos.
- **Apps nativos**: Files (inclui `.exe`/`.msi` via Wine e `.AppImage`), Browser (bloqueador nativo, anônimo, histórico, zoom/DevTools), Code, Edit, Media, Terminal, Settings, Tasks (próximo: Store).
- **Luno EXE** (`luno-exe`): handler de `.exe`/`.msi` via Wine com preparo visual do prefixo na primeira execução e registro MIME.
- **Lib compartilhada** (`luno_comum.py`): CSS GTK 3 + helpers.

---

## 🔗 Links

- Repositório: `https://github.com/FixyStudios/LunoOS`
- Releases (ISO): `https://github.com/FixyStudios/LunoOS/releases`

> Esta documentação também está em `docs/` no repositório, pronta para publicar na Wiki.
