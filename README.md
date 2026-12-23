<div align="center">

# 🐧 LunoOS

**Distribuição Linux customizada, leve e moderna — feita para leigos e para desenvolvedores.**

![Versão](https://img.shields.io/badge/vers%C3%A3o-v0.15.3--alpha-orange)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)
![Arquitetura](https://img.shields.io/badge/arquitetura-x86__64-lightgrey)
![Stack](https://img.shields.io/badge/stack-Python%203%20%2B%20GTK%203%20%2B%20Openbox-5a4a7f)
![Build ISO](https://img.shields.io/badge/build-GitHub%20Actions-2088ff)
![RAM](https://img.shields.io/badge/consumo-%3C1%25%20de%204%20GB-brightgreen)

</div>

---

## 🚀 Proposta de Valor

O **LunoOS** nasce para unir duas realidades numa só experiência:

- **Para usuários leigos:** interface limpa, intuitiva e bonita, com dock flutuante,
  menu iniciar, controles rápidos e recursos desktop — **sem depender do terminal**.
  Papel de parede, som, Wi-Fi e energia ficam a um clique.
- **Para desenvolvedores profissionais:** consumo de memória baixíssimo (abaixo de 1%
  de um sistema de 4 GB), *window tiling*, terminal nativo e ferramentas de desenvolvimento
  feitas sob medida (`Luno Terminal`, `Luno Tasks`, `Luno Code`), tudo com a mesma
  identidade visual e leveza do sistema.

Nada de Electron, nada de Node.js. **Python 3 + GTK 3 + Openbox** (com WebKit2GTK nativo
no Luno Browser), enxuto e previsível.

---

## 📋 Aplicativos Nativos

| Aplicativo | Descrição | Status |
|-----------|-----------|--------|
| **Luno Files** | Gerenciador de arquivos com lixeira, renomear, restaurar, abertura nativa, extrair/compactar (.zip, .tar.gz, .tar.xz) e execução de `.exe`/`.msi` (Wine) e `.AppImage`. | ✅ Pronto |
| **Luno EXE** | Handler de arquivos Windows (`.exe`/`.msi`) via Wine: janela de preparo do prefixo na primeira execução (`wineboot --init`), execução com `wine`/`msiexec` e registro MIME. | ✅ Pronto |
| **Luno Terminal** | Terminal embutido (VTE) com abas, copiar/colar e atalhos. | ✅ Pronto |
| **Luno Settings** | Painel de configurações: aparência/ponteiro, tela & energia, rede & Bluetooth, som e sobre. | ✅ Pronto |
| **Luno Tasks** | Gerenciador de tarefas: desempenho em tempo real (CPU/RAM/Disco) e lista de processos com finalização. | ✅ Pronto |
| **Luno Spotlight** | Busca global de aplicativos e ações com indexação instantânea no Menu Iniciar. | ✅ Pronto (via Menu) |
| **Luno Edit** | Editor de texto e código (GtkSourceView) com abas, destaque de sintaxe, busca/substituição e tema escuro. | ✅ Pronto |
| **Luno Media** | Visualizador de imagens (zoom, rotação, papel de parede) e player de áudio/vídeo com GStreamer. | ✅ Pronto |
| **Luno Code** | IDE leve: explorador de arquivos, busca global, Git (branch/status/commit/push), abas, terminal integrado (VTE), execução rápida e paleta de comandos. | ✅ Pronto |
| **Luno Browser** | Navegador web nativo (WebKit2GTK) com abas, barra unificada de endereço/busca (DuckDuckGo), favoritos persistentes, downloads com barra de progresso, bloqueador nativo de anúncios/rastreadores, janela anônima efêmera, histórico pesquisável, zoom e DevTools. | ✅ Pronto |
| **Luno Store** | Loja de aplicativos e pacotes do LunoOS. | 🔜 Previsto (etapa futura) |

> Todos os apps nativos usam **Python 3 + GTK 3** e são descobertos automaticamente pelo
> Menu Iniciar e pelos Controles Rápidos via `.desktop`.

---

## ⌨️ Atalhos de Teclado

### Sistema

| Atalho | Ação |
|--------|------|
| `Super + Space` | Alternar / abrir o Menu Iniciar |
| `Super + Enter` | Abrir o **Luno Terminal** |
| `Super + E` | Abrir o **Luno Files** |
| `Ctrl + Shift + Esc` | Abrir o **Luno Tasks** (Gerenciador de Tarefas) |
| `Print` | Capturar tela |
| `Super + Canto Esquerdo` | Abrir o **Menu Iniciar** (Hot Corner) |
| `Super + Canto Direito` | Abrir os **Controles Rápidos** (Hot Corner) |
| `Ctrl` (toque curto) | Localizar o ponteiro na tela (anel) |
| *Agitar o mouse* | Localizar o ponteiro na tela (anel) |
| `Alt + F4` | Fechar a janela ativa |
| `Alt + Tab` | Alternar entre janelas |

### Janelas

| Atalho | Ação |
|--------|------|
| `Super + ← / →` | Fixar janela à esquerda / direita (tiling) |
| `Super + ↑ / ↓` | Maximizar / restaurar janela |
| `Ctrl + Alt + ← / →` | Navegar entre monitor/espaços |
| `Super + Tab` | Alternar janelas (alternativa) |

> Os atalhos `Super+Enter`, `Super+E` e `Ctrl+Shift+Esc` estão registrados no Openbox
> (`rc.xml`). Os de tiling podem ser adicionados conforme a etapa avança.

### Luno Edit

| Atalho | Ação |
|--------|------|
| `Ctrl + T` / `Ctrl + N` | Nova aba |
| `Ctrl + W` | Fechar aba (pergunta para salvar se modificada) |
| `Ctrl + O` | Abrir arquivo(s) em abas |
| `Ctrl + S` | Salvar |
| `Ctrl + Shift + S` | Salvar como |
| `Ctrl + F` / `Ctrl + H` | Buscar / Substituir (`Esc` fecha a barra) |

### Luno Code

| Atalho | Ação |
|--------|------|
| `Ctrl + K Ctrl + O` | Abrir pasta de projeto |
| `Ctrl + O` / `Ctrl + S` / `Ctrl + Shift + S` | Abrir arquivo / Salvar / Salvar como |
| `Ctrl + T` / `Ctrl + W` | Nova aba / Fechar aba |
| `Ctrl + F` | Buscar no arquivo atual |
| `Ctrl + Shift + F` | Busca global no projeto |
| `Ctrl + Shift + E` / `Ctrl + Shift + G` | Explorador / Painel Git |
| `Ctrl + B` | Alternar barra lateral |
| `Ctrl + \`` | Alternar terminal integrado / Saída |
| `F5` ou `▶ Executar` | Executar arquivo (Python, Bash, C/C++, HTML, JSON) |
| `Ctrl + Shift + P` | Paleta de comandos |
| `Ctrl + Shift + C` / `Ctrl + Shift + V` | Copiar / Colar no terminal integrado |

### Luno Media

| Atalho | Ação |
|--------|------|
| `Espaço` | Reproduzir / pausar (modo áudio/vídeo) |
| `←` / `→` | Navegar imagens da pasta (ou avançar/voltar 10 s na mídia) |
| `+` / `-` | Zoom da imagem (`0` ajusta à tela) |
| `R` | Girar imagem 90° |

### Luno Browser

| Atalho | Ação |
|--------|------|
| `Ctrl + T` / `Ctrl + W` | Nova aba / fechar aba ativa |
| `Ctrl + Tab` / `Ctrl + Shift + Tab` | Próxima aba / aba anterior |
| `Ctrl + L` | Focar a barra de endereço e pesquisa |
| `Ctrl + Shift + N` | Nova janela anônima (contexto efêmero, sem histórico/cookies/cache em disco) |
| `Ctrl + H` | Abrir histórico pesquisável (`~/.config/luno/browser_history.json`) com opção de limpar |
| `Ctrl + +` / `Ctrl + -` / `Ctrl + 0` | Aumentar / diminuir / restaurar o zoom da página |
| `F12` ou `Ctrl + Shift + I` | Abrir as Ferramentas do desenvolvedor (WebInspector) |
| `Alt + ←` / `Alt + →` | Voltar / avançar na página |
| `F5` ou `Ctrl + R` | Recarregar a página |
| `Esc` | Parar o carregamento |
| Escudo na barra de navegação | Ver bloqueios da página e ativar/desativar o bloqueador de anúncios só neste site (salvo em `browser.json`) |
| `⋮` na barra de navegação | Janela anônima, histórico, DevTools, zoom e bloqueador do site |
| `★` na barra de endereço | Adicionar/remover favorito (salvo em `~/.config/luno/browser.json`) |
| Barra inferior de downloads | Mostrar progresso, abrir o arquivo ou abrir a pasta no Luno Files |

> Endereços e domínios vão direto para a página; textos livres viram busca no DuckDuckGo.
> Links externos abrem no Luno Browser (`BROWSER=luno-browser`, `mimeapps.list` e `.desktop`).

---

## ⬇️ Como Baixar e Testar

### Baixar a ISO

1. Abra a aba **Releases** do repositório: `https://github.com/FixyStudios/LunoOS/releases`
2. Baixe `lunoos.iso` (anexo direto, **sem zip**).
3. A cada build, a Release `latest` é atualizada automaticamente pelo GitHub Actions.

### Download acelerado (aria2c)

```bash
aria2c -x 16 -s 16 -k 1M "https://github.com/FixyStudios/LunoOS/releases/download/latest/lunoos.iso"
```

### Testar no QEMU

```bash
qemu-system-x86_64 -m 2048 -cdrom lunoos.iso \
  -device usb-tablet -device intel-hda -device hda-duplex
```

### Gravar em pendrive

```bash
# Linux
sudo dd if=lunoos.iso of=/dev/sdX bs=4M status=progress oflag=sync

# Windows (ferramenta recomendada: Rufus ou balenaEtcher)
```

> Substitua `/dev/sdX` pelo dispositivo correto (cuidado: apaga o pendrive).

---

## 🗺️ Histórico de Versões / Changelog

> Versão atual: **v0.15.3-alpha**

| Versão | Data | O que entrou |
|--------|------|-------------|
| **v0.15.3-alpha** | 2026-12-23 | Fix: blocos pretos na tela — Picom compositor não compositado (`is_composited()`); `picom.conf` com `backend="xrender"`, `use-damage=false`, sombras excluídas para docks/menus/popups, `blur-background=false`; `meu-shell` adiciona fallback fundo sólido `#1e1e24` quando não compositado. Fix: erro `g-io-error-quark (15)` ao abrir arquivos comuns — `luno-files` reescrito `abrir()` com mapeamento por extensão (imagens/áudio/vídeo → `luno-media`, texto/código → `luno-edit`, `.exe`/`.msi`/`.bat` → `luno-exe`, `.deb` → `instalar_deb()`, `.AppImage` → `executar_appimage()`) antes de fallback `Gio.AppInfo`. Fix: sites não abrem no `luno-browser` — User-Agent realista em `WebKit2.Settings`, sinais `close` (não fecha janela principal, apenas aba) e `web-process-terminated` (aviso na aba, navegador segue aberto), bloqueador de anúncios não bloqueia mais CDNs (cdnjs, jsdelivr, githubusercontent, imgur, prnt.sc, Google Fonts, etc.). Atualização: `packages.list` adiciona `glib-networking`, `libsoup-3.0-0`, `libegl1`, `desktop-file-utils`; `build.sh` executa `update-desktop-database` e `update-mime-database` no chroot. Arquivos afetados: `picom.conf`, `meu-shell`, `luno-files`, `luno-browser`, `packages.list`, `build.sh`. |
| **v0.15.2-alpha** | 2026-12-23 | Fix: `.deb` não abria (saída 15) — `categoria_arquivo()` não reconhecia `.deb`; adicionada `EXT_DEB`, categoria `"deb"` e método `instalar_deb()` via `pkexec apt install -y` (`luno-files`); fix: browser fechava silenciosamente em sites complexos — removido `MutationObserver` (`subtree: true, attributes: true`) do script de bloqueio de anúncios injetado via `WebKit2.UserScript` que causava loop/crash silencioso do WebKit2GTK (`luno-browser`). Arquivos afetados: `luno-files`, `luno-browser`. |
| **v0.15.1-alpha** | 2026-12-23 | Fix: quebra de inicialização gráfica (commit b005ec9) — `Gtk.CssProvider.load_from_data()` falhava com `GLib.Error` devido a `transition` e `selection-mode: none` não suportados pelo GTK 3, derrubando meu-shell, luno-ponteiro, luno-files etc. antes de qualquer janela abrir. Remoção das propriedades inválidas de todos os `load_from_data()`, `try/except GLib.Error` com fallback CSS mínimo em `estilo()` (`luno_comum.py`) e nos apps (`meu-shell`, `luno-ponteiro`, `luno-browser`, `luno-files`, `luno-edit`, `luno-code`, `luno-media`, `luno-exe`); `autostart` robusto com redirect para `/tmp/luno-session.log` e comandos em `&`; `build.sh` normaliza LF (`sed 's/\r$//'`) em scripts copiados. Arquivos afetados: `luno_comum.py`, `meu-shell`, `luno-ponteiro`, `luno-browser`, `luno-files`, `luno-edit`, `luno-code`, `luno-media`, `luno-exe`, `autostart`, `build.sh`. |
| **v0.15.0-alpha** | 2026-12-23 | Etapa 11 — Redesign visual estilo Linux Mint e otimização extrema de RAM: `luno_comum.py` refatorado com Design System Mint-Y Dark (paleta #1e1e24/#252d3e/#2d2d37, destaque esmeralda #35a854, tipografia Inter, hierarquia visual, componentes com border-radius: 8px e transições suaves); tema Openbox LunoOS-Dark com bordas 1px, botões minimalistas e menu/OSD polidos; `picom.conf` com sombras suaves (shadow-radius 14, opacity 0.35) e modo lite automático via `luno-otimizar-sessao` e `luno-lowram-guard` (<= 2048 MB desativa animações/blur, <= 1536 MB limita navegador); `meu-shell` e `luno-ponteiro` com ícones Papirus-Dark, dock com sombra/profundidade e Menu Iniciar com rodapé de sessão (Bloquear/Reiniciar/Desligar); `luno-files` CSS de menu atualizado; otimização de RAM: `sysctl` com swappiness=150/vfs_cache_pressure=50/page-cluster=0/dirty ratios, `earlyoom` habilitado e configurado em `/etc/earlyoom.conf`, `zram` zstd 50% pri=100, `grub.cfg` com opção "Modo Turbo (toram)", serviços desnecessários mascarados (ModemManager, cups-browsed, man-db, e2scrub). Arquivos afetados: `luno_comum.py`, `themerc`, `rc.xml`, `picom.conf`, `meu-shell`, `luno-ponteiro`, `luno-files`, `build.sh`, `packages.list`, `grub.cfg`, `99-luno-performance.conf`, `earlyoom.conf`, `luno-otimizar-sessao`, `luno-lowram-guard`, `autostart`, `aparencia.json`. |
| **v0.14.2-alpha** | 2026-12-23 | Fix: navegador não crasha mais em alguns sites (remoção do override invasivo de `Element.prototype.setAttribute` e `try/catch` defensivo em `fetch`/`XMLHttpRequest` do bloqueador de anúncios — `luno-browser`); `luno-files` agora abre arquivos de jogo/programa (`.jar` via `java -jar`, `.sh`/`.bash` via `bash`, `.bat`/`.com` via Wine/`luno-exe`); `luno-exe` aceita URIs `file://` passadas por `.desktop`. Arquivos afetados: `luno-browser`, `luno-files`, `luno-exe`. |
| **v0.14.1-alpha** | 2026-12-23 | Fix: execução de `.exe`/`.msi` deixando de travar no download de Wine Mono/Gecko — `luno-exe` força `WINEDLLOVERRIDES="mscoree,mshtml="`, `WINEDEBUG=-all`, `WINEPREFIX=~/.wine` e `WINEARCH=win64` (fallback automático em prefixo existente), captura o stderr/log do Wine e abre janela GTK com o motivo exato e botão "Copiar log" quando o código de saída não é zero; `luno-files` lança `.exe`/`.AppImage`/editores com `cwd` = pasta do arquivo, `start_new_session=True` e `APPIMAGE_EXTRACT_AND_RUN=1` para AppImages em modo Live (OverlayFS/SquashFS, sem FUSE); sessão Openbox exporta `DISPLAY`/`XAUTHORITY`/`PATH`, inicializa D-Bus (`dbus-update-activation-environment --systemd --all` ou `dbus-launch`) e sobe agente Polkit (`lxpolkit`/`polkit-gnome`); `packages.list` inclui `fonts-wine`, `cabextract`, `dbus-x11` e `lxpolkit`, e `build.sh` mantém `dpkg --add-architecture i386` antes do `apt-get update`. |
| **v0.14.0-alpha** | 2026-12-22 | Feature: suporte nativo a arquivos Windows (`.exe`/`.msi` via Wine) e Linux (`.AppImage`) no Luno Files — `luno-exe` (GTK 3 com tema escuro, janela "Preparando ambiente Windows (Wine) pela primeira vez..." + `wineboot --init` quando `~/.wine` não existe, execução com `wine`/`msiexec /i` e registro MIME `application/x-ms-dos-executable`/`application/x-msi` em `luno-exe.desktop` e `mimeapps.list`); duplo clique no Luno Files chama `luno-exe` para `.exe`/`.msi` e aplica `chmod +x` automático ao executar `.AppImage`; `dpkg --add-architecture i386` no `build.sh` (antes do `apt-get update` do chroot), pacotes `wine`, `wine32:i386`, `wine64`, `libfuse2t64`, `libsdl2-2.0-0` e `mesa-utils` no `packages.list`, e `chmod 755` para `luno-exe`. |
| **v0.13.0-alpha** | 2026-12-22 | Etapa 10: Luno Browser avançado — bloqueador nativo de anúncios/rastreadores (`WebKit2.UserContentFilter` + script de contagem via `UserContentManager`), escudo com contador por página, ativação/desativação por site persistida em `~/.config/luno/browser.json`, janela anônima (`Ctrl+Shift+N`, `WebContext.new_ephemeral()` sem histórico/cookies/cache em disco), histórico pesquisável (`Ctrl+H`) persistido atomicamente em `~/.config/luno/browser_history.json` com opção de limpar, zoom (`Ctrl++`/`Ctrl+-`/`Ctrl+0`), DevTools (`F12`/`Ctrl+Shift+I`, `WebInspector`), aceleração por hardware e mídia/HTML5 vídeo no WebKit; tema Openbox escuro `LunoOS-Dark` (`#1b1730`/`#2a2447`) e margem inferior de 78 px no `rc.xml`; `meu-shell` sem linha de status duplicada, badge em pílula compacta e ícones temáticos da dock com fallback Adwaita/Papirus. |
| **v0.12.0-alpha** | 2026-12-22 | Etapa 9: Luno Browser (`luno-browser`, Python 3 + GTK 3 + WebKit2GTK 4.1/4.0) com abas dinâmicas (`Ctrl+T`/`Ctrl+W`, títulos, `+`/`×`), navegação (voltar/avançar, recarregar/parar, início), barra unificada de endereço/pesquisa (URL/domínio direto e busca no DuckDuckGo), barra fina de progresso, favoritos com estrela `★` e barra rápida persistidos atomicamente em `~/.config/luno/browser.json`, downloads automáticos em `~/Downloads` com barra discreta de progresso e ações para abrir arquivo ou pasta no Luno Files (argumento inicial no `luno-files`), integração na Dock, Menu Iniciar/Spotlight, `.desktop` com handlers http/https/HTML/XML, `mimeapps.list`, `BROWSER=luno-browser`, pacotes WebKit2GTK/GStreamer no `packages.list` e `chmod 755` no `build.sh`. |
| **v0.11.0-alpha** | 2026-12-22 | Etapa 8: Luno Code (`luno-code`, IDE leve em GTK 3 + GtkSourceView + Vte.Terminal) com Activity Bar, Explorador (árvore, novo arquivo/pasta, renomear/excluir via menu de contexto), Busca Global (`Ctrl+Shift+F`), painel Git (branch, `git status --short`, Commit/Push), abas com indicador `•`, numeração de linhas, sintaxe, auto-indentação, fechamento automático de pares e busca interna (`Ctrl+F`), terminal integrado e aba Saída/Execução (`Ctrl+\``), execução rápida (`F5`/▶ para Python, Bash, C/C++, HTML e JSON), Paleta de Comandos (`Ctrl+Shift+P`) e barra de status; integração no Menu/Spotlight (`luno-ponteiro`), Modo Dev no `luno-settings`, "Abrir com Luno Code" no `luno-files`, `luno-code.desktop`, `git`/`build-essential` no `packages.list` e `chmod 755` no `build.sh`. |
| **v0.10.0-alpha** | 2026-12-22 | Etapa 7: Luno Edit (`luno-edit`, GtkSourceView, abas, sintaxe, busca/substituição), Luno Media (`luno-media`, imagens/GIF/WebP/SVG + áudio/vídeo GStreamer + papel de parede em `aparencia.json`), Luno Files com associação a Edit/Media e menu de contexto Extrair aqui / Compactar em .zip, `luno-edit.desktop`, `luno-media.desktop`, `mimeapps.list`, Luno Edit/Media no Menu e Spotlight instantâneo (`luno-ponteiro`), pacotes GtkSourceView/GStreamer/WebP em `packages.list` e `chmod 755` no `build.sh`. |
| **v0.9.0-alpha** | 2026-12-22 | Animações com picom e controle no Luno Settings, ZRAM (zstd), ajustes de boot e sysctl, ZRAM e "Otimizar Memória" no Luno Tasks. |
| **v0.8.0-alpha** | 2026-12-22 | Docs & CI: README completo, regras permanentes (`.cursorrules`, `.kilocode/rules/lunoos.md`), wiki em `docs/`, Release `latest` direta no workflow, squashfs zstd alta taxa. |
| **v0.7.0-alpha** | 2026-12-22 | Luno Tasks (desempenho + processos), Settings com 5 abas (Tela/Energia, Rede/Bluetooth), atalho `Ctrl+Shift+Esc`, dock com indicadores. |
| **v0.6.0-alpha** | 2026-12-22 | Polish visual: dock flutuante, busca no Menu, controles rápidos com sliders, CSS GTK global (`luno_comum.py`). |
| **v0.5.0-alpha** | 2026-12-22 | Shell, ponteiro (anel, hot corners, cantos), Files e Terminal. |
| **v0.1.0-alpha** | 2026-12-22 | Build inicial: base Debian, Openbox, shell e ponteiro. |

---

## 🛠️ Desenvolvimento

- **Build da ISO:** `sudo bash meu-os/build.sh` (gera `meu-os/lunoos.iso`).
- **Empacotamento:** squashfs com `zstd` de alta taxa.
- **Dependências:** `meu-os/config/packages.list` (só pacotes Debian).
- **Validação:** `python3 -m py_compile` em todo script Python antes de enviar.

---

## 📁 Estrutura

```
meu-os/
├── build.sh                     # gera lunoos.iso
├── config/
│   ├── packages.list            # dependências Debian
│   └── grub.cfg
├── rootfs/
│   ├── etc/skel/.config/...     # openbox, luno, gtk
│   └── usr/local/bin/           # apps nativos (meu-shell, luno-*)
│   └── usr/local/lib/lunoos/    # luno_comum.py (CSS/helpers)
└── tools/gerar_cursores.py
docs/                            # wiki (Home, Guia, Dev, Roadmap)
.github/workflows/iso.yml        # build + Release latest
```

---

## 📄 Licença

MIT — veja `LICENSE` (se não existir, contato o mantenedor).

<div align="center">

**Feito com 💙 para a comunidade LunoOS.**

</div>
