# 🛠 Modo Dev e Atalhos (desenvolvedor)

Guia para quem quer entender, desenvolver ou contribuir com o **LunoOS**.

## 🧱 Stack

- **Python 3 + GTK 3 + Openbox + Xorg.** Sem Electron/Node.
- Identidade visual: `#1b1730` / `#2a2447` / `#f2b134` (ver `luno_comum.py`).
- Lib compartilhada: `meu-os/rootfs/usr/local/lib/lunoos/luno_comum.py` (CSS GTK + helpers
  `estilo`, `ler`, `gravar`, `rodar`, `em_fundo`, `aviso`, `perguntar`, `botao`, `secao`, `card`).

## ⌨️ Atalhos de teclado

### Sistema (Openbox — `rootfs/etc/skel/.config/openbox/rc.xml`)
- `Super+Enter` → `luno-terminal`
- `Super+E` → `luno-files`
- `Ctrl+Shift+Esc` → `luno-tasks`
- `Alt+F4` fechar janela, `Alt+Tab` alternar.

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
- **Luno Code** (`luno-code`): IDE leve com Activity Bar, Explorador (árvore, menu de contexto),
  Busca Global (`Ctrl+Shift+F`), Git (branch/status/commit/push), abas com indicador `•`,
  auto-indentação e fechamento de pares, busca interna (`Ctrl+F`), terminal integrado VTE e
  Saída/Execução (`Ctrl+\``), execução rápida (`F5`/▶) e Paleta de Comandos (`Ctrl+Shift+P`).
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
│   ├── etc/skel/.config/openbox/  # rc.xml (atalhos), autostart
│   ├── etc/skel/.config/luno/     # aparencia.json (padrão)
│   ├── usr/local/bin/             # apps nativos (executáveis)
│   ├── usr/local/lib/lunoos/      # luno_comum.py
│   └── usr/share/applications/    # .desktop (descoberta no Menu/Dock)
└── tools/gerar_cursores.py
```

## 🔨 Construir localmente

```bash
sudo bash meu-os/build.sh     # gera meu-os/lunoos.iso
```

Requer WSL/Linux (debootstrap, xorriso, grub, squashfs-tools). O build salva em
`/var/tmp/meu-os-build`.

## ✅ Validação antes do push

```bash
python3 -m py_compile <script.py>
```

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
