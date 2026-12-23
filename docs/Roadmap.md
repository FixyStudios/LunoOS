# 🗺️ Roadmap do LunoOS

Plano completo em **16 etapas**, com status do que já foi concluído e o que vem a seguir.
Versão atual: **v0.13.0-alpha**.

## Etapas

| # | Etapa | Descrição | Status |
|---|-------|-----------|--------|
| 1 | Base + Shell | Debian base, Openbox, `meu-shell` (dock, relógio, status), `luno-ponteiro` (anel, hot corners), autostart. | ✅ Concluída |
| 2 | Apps básicos | `luno-files`, `luno-terminal`, `luno-settings` (aparente/rede/som/sobre). | ✅ Concluída |
| 3 | Polish visual | Dock flutuante, busca no Menu, controles rápidos, CSS GTK global (`luno_comum.py`). | ✅ Concluída |
| 4 | Luno Tasks | Gerenciador: desempenho (CPU/RAM/Disco) + processos + finalização. Atalho `Ctrl+Shift+Esc`. | ✅ Concluída |
| 5 | Settings avançado | Tela/Energia (xrandr/xset), Rede/Bluetooth (nmcli/bluetoothctl), Som (pactl), Atalhos/Sobre. | ✅ Concluída |
| 6 | Docs & CI | README completo, regras permanentes, `docs/` (wiki), Release `latest` direta, squashfs zstd alta taxa. | ✅ Concluída |
| 7 | Luno Edit | Editor de texto leve integrado (abas, salvar, atalhos, GtkSourceView, sintaxe e busca/substituição). | ✅ Concluída |
| 8 | Luno Media | Visualizador de imagens e player de mídia (GStreamer + PipeWire/pactl), com papel de parede e compactados no Files. | ✅ Concluída |
| 9 | Luno Code | IDE leve (GtkSourceView, explorador, busca global, Git, terminal integrado, execução rápida e paleta de comandos). | ✅ Concluída |
| 10 | Luno Spotlight | Busca global avançada (apps, ações, arquivos, comandos). | 🟡 Parcial (apps/ações via Menu, busca instantânea) |
| 11 | Window Tiling | Tiling nativo (Super+Setas, regiões), layouts, atalhos de janela. | 🔜 Prevista |
| 12 | Luno Browser | Navegador web leve e nativo (GTK 3 + WebKit2GTK): abas, endereço/busca, favoritos, downloads, bloqueador nativo de anúncios/rastreadores, janela anônima, histórico pesquisável, zoom e DevTools. | ✅ Concluída |
| 13 | Luno Store | Loja de apps/pacotes, instalação e atualizações. | 🔜 Prevista |
| 14 | Performance | Perfilamento de memória/CPU, otimizações, consumo <1% de 4 GB (validação). | 🟡 Em andamento |
| 15 | Localização/a11y | i18n completo, tema, acessibilidade (tamanho/foco). | 🔜 Prevista |
| 16 | Lançamento estável | Releases por versão, testes em hardware real, documentação final. | 🔜 Prevista |

## ✅ Concluído até agora (v0.13.0-alpha)

- Build via GitHub Actions → Release `latest` com ISO direta (sem zip).
- Dock flutuante com ícones temáticos (fallback Adwaita/Papirus), relógio em português, badge compacto de rede/som e indicadores de apps abertos.
- Ponteiro: anel, Hot Corners (com toggle), Menu com busca instantânea, Controles Rápidos com sliders.
- Luno Files (extração/compactação nativa e abertura no Edit/Media/Code), Luno Terminal, Luno Settings (6 abas, incluindo Modo Dev), Luno Tasks (desempenho + processos).
- Luno Edit (GtkSourceView, abas, sintaxe, busca/substituição), Luno Media (imagem/áudio/vídeo com GStreamer), Luno Code (IDE leve com Git, terminal VTE, busca global e execução rápida) e Luno Browser avançado (bloqueador nativo de anúncios/rastreadores por site, janela anônima efêmera, histórico pesquisável, zoom, DevTools e aceleração de mídia/HTML5 vídeo).
- Tema Openbox escuro `LunoOS-Dark` (`#1b1730`/`#2a2447`) e margem inferior de 78 px para a dock.
- Navegador padrão do sistema (`mimeapps.list`, `.desktop`, `BROWSER=luno-browser`) com links externos abrindo no Luno Browser.
- Animações com picom e `luno_efeitos.py` respeitadas pelos novos apps.
- CSS GTK global, scripts executáveis, `packages.list` Debian válido, associações MIME (`mimeapps.list`).
- README completo, regras permanentes, `docs/` (Home, Guia, Dev, Roadmap).

## 🎯 Próximas prioridades

1. Iniciar **Window Tiling** (etapa 11).
2. Validar consumo de memória (etapa 14) e ampliar **Luno Spotlight** para arquivos/comandos (etapa 10).
3. Preparar **Luno Store** (etapa 13) sobre a base nativa leve.
