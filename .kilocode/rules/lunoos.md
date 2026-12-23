# Regras Permanentes do LunoOS

> Este arquivo é **regra obrigatória** para todas as tarefas futuras no repositório
> `FixyStudios/LunoOS`. Também existe em `.kilocode/rules/lunoos.md` para o Agent Manager/Kilo.

## 1. Versionamento semântico obrigatório

A **cada** nova etapa, feature ou correção enviada ao repositório:

1. Incrementar a versão semântica do LunoOS (`vMAJOR.MINOR.PATCH`).
   - Correção de bug → `PATCH` (ex: `v0.8.0-alpha` → `v0.8.1-alpha`).
   - Nova feature/aba/tela → `MINOR` (ex: `v0.8.1-alpha` → `v0.9.0-alpha`).
   - Breaking change na interface/atalhos → `MAJOR`.
2. Atualizar a **badge de versão** no `README.md` (cabeçalho).
3. Atualizar a seção **"Histórico de Versões / Changelog"** no `README.md` com as entradas
   da versão (data, o que entrou, arquivos/componentes afetados).
4. Só então dar `git add .`, `git commit` e `git push origin main`.

Formato sugerido do commit: `Etapa N: <resumo>` ou `Fix: <resumo>`.

## 2. Stack obrigatória (leve, sem Electron)

- **Somente Python 3 + GTK 3 + Openbox + Xorg.**
- **NÃO usar Electron, Node.js ou frameworks pesados.** Exceção controlada: WebKit2GTK nativo
  (`gir1.2-webkit2-4.1` / `libwebkit2gtk-4.1-0`) apenas no Luno Browser.
- Identidade visual (Mint-Y Dark): base `#1e1e24` / superfície `#272730` / hover-seleção `#32323e` / destaque `#35a854` (hover `#3db85f`), bordas 1px; ícones `Papirus-Dark` e fonte `Inter`/`Noto Sans` (ver `luno_comum.py` e `settings.ini`).
- CSS somente com propriedades válidas no GTK 3.24 (proibido `selection-mode`, `gap`, variáveis web). Novos carregamentos CSS devem passar por `luno_comum.aplicar_css`/`provedor_css` (com `try/except` e fallback). Em `themerc` do Openbox apenas cores `#RRGGBB` e chaves exatas (sem `rgba()` e sem curinga `*`).
- Validar toda alteração Python com `python3 -m py_compile <arquivo>` antes do `git push`.
- Se adicionar biblioteca Python/GTK, registrar o pacote Debian correspondente em
  `meu-os/config/packages.list` (nomes Debian, não Arch).

## 3. Estrutura do `meu-os/`

- `build.sh` gera `lunoos.iso` (squashfs `zstd` de alta taxa).
- `rootfs/usr/local/bin/`: apps nativos (`meu-shell`, `luno-ponteiro`, `luno-files`,
  `luno-terminal`, `luno-settings`, `luno-tasks`, `luno-edit`, `luno-media`, `luno-code`,
  `luno-browser`). Scripts precisam ser executáveis (`chmod +x` / bit `100755` no git).
- `rootfs/usr/local/lib/lunoos/luno_comum.py`: CSS GTK 3 + helpers compartilhados.
- `rootfs/etc/skel/.config/openbox/rc.xml`: atalhos (`Super+Enter`, `Super+E`,
  `Ctrl+Shift+Esc` → `luno-tasks`).
- `config/packages.list`: dependências Debian.
- Apps devem ser descobertos pelo `Gio.AppInfo` (ter `.desktop` em
  `rootfs/usr/share/applications/`) para aparecerem no Menu Iniciar e Controles Rápidos.

## 4. Qualidade antes do push

- `python3 -m py_compile` em todo script Python modificado.
- Validar YAML do workflow (`.github/workflows/iso.yml`) sem indentação quebrada.
- Não deixar scripts inexecutáveis, imports faltando ou `sys` sem import.
- Confirmar que `packages.list` não contém nomes de Arch (`bluez-utils`, etc.).

## 5. Distribuição

- ISO publicada direto na aba **Releases** (tag `latest`) via `softprops/action-gh-release@v2`,
  sem zip extra. Downloads diretos em alta velocidade.
