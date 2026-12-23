# 🛠 Modo Dev e Atalhos (desenvolvedor)

Guia para quem quer entender, desenvolver ou contribuir com o **LunoOS**.

## 🧱 Stack

- **Python 3 + GTK 3 + Openbox + Xorg.** Sem Electron/Node; WebKit2GTK (`gir1.2-webkit2-4.1`
  e `libwebkit2gtk-4.1-0`) é usado apenas no navegador nativo Luno Browser.
- Identidade visual: `#1b1730` / `#2a2447` / `#f2b134` (ver `luno_comum.py`).
- Lib compartilhada: `meu-os/rootfs/usr/local/lib/lunoos/luno_comum.py` (CSS GTK + helpers
  `estilo`, `ler`, `gravar`, `rodar`, `em_fundo`, `aviso`, `perguntar`, `botao`, `secao`, `card`).

## ⌨️ Atalhos de teclado

### Sistema (Openbox — `rootfs/etc/skel/.config/openbox/rc.xml`)
- `Super+Enter` → `luno-terminal`
- `Super+E` → `luno-files`
- `Ctrl+Shift+Esc` → `luno-tasks`
- `Alt+F4` fechar janela, `Alt+Tab` alternar.
- Tema escuro `LunoOS-Dark` (`rootfs/usr/share/themes/LunoOS-Dark/openbox-3/themerc`,
  barras de título `#1b1730` ativa / `#2a2447` inativa) e
  `<margins><bottom>78</bottom></margins>` para reservar o espaço da dock.

### Ponteiro (`luno-ponteiro`)
- `Ctrl` toque curto → anel de localização.
- Agitar o mouse 3 voltas → anel.
- Hot corners: topo-esquerdo → Menu; topo-direito → Controles Rápidos.

### Janelas (tiling — conforme etapa)
- `Super+←/→` fixar; `Super+↑/↓` maximizar; `Ctrl+Alt+←/→` alternar monitor.

## 💻 Apps de desenvolvimento

- **Luno Terminal** (`luno-terminal`): VTE com abas, Ctrl+Shift+T/W/C/V.
- **Luno Tasks** (`luno-tasks`): desempenho (CPU/RAM/Disco a cada 1,5 s) e processos
  (busca, ordenação, finalizar com SIGTERM/SIGKILL e confirmação para críticos).
- **Luno Edit** (`luno-edit`): GtkSourceView com abas, destaque de sintaxe, busca/substituição (`Ctrl+F`).
- **Luno Media** (`luno-media`): imagens (GdkPixbuf/Cairo) e áudio/vídeo (GStreamer `playbin`).
- **Luno Files / Luno EXE** (`luno-files`, `luno-exe`): gerenciador com extração/compactação e
  execução nativa de `.exe`/`.msi` via Wine (`luno-exe`: janela de preparo na primeira execução
  com `wineboot --init` quando `~/.wine` não existe, `wine`/`msiexec /i`, registro MIME em
  `luno-exe.desktop`/`mimeapps.list`) e `.AppImage` (`chmod +x` automático e execução direta).
- **Luno Code** (`luno-code`): IDE leve com Activity Bar, Explorador (árvore, menu de contexto),
  Busca Global (`Ctrl+Shift+F`), Git (branch/status/commit/push), abas com indicador `•`,
  auto-indentação e fechamento de pares, busca interna (`Ctrl+F`), terminal integrado VTE e
  Saída/Execução (`Ctrl+\``), execução rápida (`F5`/▶) e Paleta de Comandos (`Ctrl+Shift+P`).
- **Luno Browser** (`luno-browser`, também padrão do sistema via `.desktop`/`mimeapps.list`):
  navegador nativo em GTK 3 + WebKit2GTK 4.1 (fallback 4.0) com abas (`Ctrl+T`, `Ctrl+W`,
  `Ctrl+Tab`), barra unificada de endereço/busca (DuckDuckGo), barra de progresso fina,
  favoritos em `~/.config/luno/browser.json` (gravação atômica), downloads em `~/Downloads`
  (`WebContext::download-started`, nomes únicos e barra inferior com abrir arquivo/pasta no
  Luno Files) e abertura por argumentos CLI (`%U`). Bloqueador nativo de anúncios/rastreadores
  com `WebKit2.UserContentFilter` (regras de rede + `css-display-none`) e script de contagem
  via `UserContentManager`, escudo com contador por página e ativação/desativação por site
  persistida em `browser.json` (`bloqueio_desativado`). Janela anônima (`Ctrl+Shift+N` ou
  `--anonimo`/`-n`) com `WebContext.new_ephemeral()`, sem histórico/cookies/cache em disco;
  histórico pesquisável (`Ctrl+H`) gravado atomicamente em
  `~/.config/luno/browser_history.json`; zoom (`Ctrl++`/`Ctrl+-`/`Ctrl+0`); DevTools
  (`F12`/`Ctrl+Shift+I`, `WebInspector`); aceleração por hardware (`HardwareAccelerationPolicy`)
  e mídia/HTML5 vídeo habilitados nas `WebKit2.Settings`. Atalhos: `Alt+←/→`, `Ctrl+R`/`F5`,
  `Esc`, `Ctrl+L`, `⋮` (menu com anônima, histórico, DevTools, zoom e bloqueador do site).
- **Modo Dev:** o shell/ponteiro leem `~/.config/luno/*.json` (aparencia, ponteiro);
  alterações são aplicadas na hora pelo `luno-ponteiro` (watch de mtime). O `luno-settings`
  também tem a aba **Modo Dev** com atalhos rápidos para Luno Code/Edit/Terminal/Files/Tasks.

## 🗂️ Estrutura do `meu-os/`

```
meu-os/
├── build.sh                       # gera lunoos.iso (squashfs zstd alta taxa)
├── config/
│   ├── packages.list              # dependências Debian
│   └── grub.cfg
├── rootfs/
│   ├── etc/skel/.config/openbox/  # rc.xml (atalhos, tema LunoOS-Dark, margem da dock), autostart
│   ├── etc/skel/.config/luno/     # aparencia.json, browser.json (favoritos/bloqueio_desativado), ponteiro.json
│   ├── usr/local/bin/             # apps nativos (executáveis, inclui luno-browser e luno-exe)
│   ├── usr/local/lib/lunoos/      # luno_comum.py
│   ├── usr/share/themes/LunoOS-Dark/openbox-3/themerc  # tema escuro do Openbox
│   └── usr/share/applications/    # .desktop (descoberta no Menu/Dock, inclui luno-exe.desktop)
└── tools/gerar_cursores.py
```

## 🔨 Construir localmente

```bash
sudo bash meu-os/build.sh     # gera meu-os/lunoos.iso
```

Requer WSL/Linux (debootstrap, xorriso, grub, squashfs-tools). O build salva em
`/var/tmp/meu-os-build`. O `build.sh` habilita a arquitetura `i386` no chroot
(`dpkg --add-architecture i386`) antes do `apt-get update` para instalar o Wine 32-bit,
além de `wine`, `wine32:i386`, `wine64`, `libfuse2t64`, `libsdl2-2.0-0` e `mesa-utils`.

## ✅ Validação antes do push

```bash
python3 -m py_compile <script.py>
```

Também vale validar o `.desktop`, e para o navegador vale rodar os testes GUI em Xvfb
(`xvfb-run -a dbus-run-session -- ...`) cobrindo abas, URLs/busca, favoritos, downloads,
bloqueador nativo e por site, histórico pesquisável, janela anônima, zoom, DevTools,
aceleração/mídia e `Gio.AppInfo.launch_default_for_uri("https://example.com")`. Para o
Luno EXE/Files vale testar a janela de preparo (`wineboot --init`), o registro MIME
(`luno-exe.desktop`/`mimeapps.list`), `wine`/`msiexec` e `chmod +x` + execução de `.AppImage`.

Sempre confirme:
- imports completos (ex.: `sys` quando usar `sys.path`),
- scripts executáveis (bit `100755`),
- `packages.list` só com nomes Debian (não Arch),
- YAML do workflow sem indentação quebrada.

## 🌿 Versionamento

- A cada etapa/feature/correção: incremente a versão semântica e atualize
  badge + Changelog no `README.md` (ver `.kilocode/rules/lunoos.md`).
- Empurre para `origin/main`; o workflow gera a ISO e publica a Release `latest`.

## 📦 Publicação da ISO

O workflow `.github/workflows/iso.yml` compila a ISO e usa
`softprops/action-gh-release@v2` (tag `latest`, `permissions: contents: write`)
para publicar `lunoos.iso` direto, sem zip.
