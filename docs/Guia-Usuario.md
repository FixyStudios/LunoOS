# 🧑‍🚀 Guia do Usuário (iniciante)

Este guia mostra o básico do **LunoOS** para quem nunca usou um sistema Linux: nada exige
usar o terminal.

## 🖱️ A Dock (barra inferior)

A dock flutuante aparece na parte inferior da tela com os atalhos dos apps:

- **Arquivos**, **Navegador**, **Terminal**, **Ajustes**, **Tarefas** — abrem o app correspondente.
- **Wi-Fi**, **Volume −/+**, **Mudo** — controles rápidos de rede e som.
- **Reiniciar / Desligar** — o primeiro clique pede confirmação; o segundo executa.

> Ícone de aplicativo **ativo** (borda amarela) indica que o app está aberto.

## 🧭 O Ponteiro e os Cantos Ativos

- **Localizar o ponteiro:** toque em `Ctrl` sozinho (e solte rápido) **ou** agite o mouse
  para 3 voltas — surge um anel amarelo mostrando onde está o cursor.
- **Hot Corners:** mova o mouse para o canto superior esquerdo → **Menu Iniciar**;
  canto superior direito → **Controles Rápidos**.
- Você pode ativar/desativar esses comportamentos em **Ajustes → Aparência & Ponteiro**.

## 🎨 Papel de parede e aparência

Em **Ajustes → Aparência & Ponteiro**:

- Escolha um **degradê** (Noite, Aurora, Oceano, Brasa, Nevoa) ou uma **imagem**.
- Ou abra uma imagem no **Luno Media** e clique em **Definir como Papel de Parede**.
- Ajuste o **tamanho do cursor** (24/32/48) e a **cor do anel** de localização.
- Ative/desative os **cantos ativos**.
- As janelas usam o tema escuro **LunoOS-Dark** (barras de título `#1b1730`/`#2a2447`)
  e a dock reserva uma margem inferior para não cobrir o conteúdo.

## 🔊 Som

Em **Ajustes → Som** (ou no botão da dock):

- Volume mestre (deslizante), **mudo** e escolha de **saída/entrada** (`pactl`).
- A dock tem botões rápidos de volume e mudo.

## 📶 Wi-Fi e Bluetooth

Em **Ajustes → Rede & Bluetooth**:

- **Wi-Fi:** clique em **Procurar redes** e selecione a rede; informe a senha se necessário (`nmcli`).
- **Bluetooth:** **Alternar Bluetooth** e use **Emparelhar** nos dispositivos (`bluetoothctl`).

## 🖥️ Tela e energia

Em **Ajustes → Tela & Energia**:

- Escolha a **resolução** da tela (`xrandr`).
- Defina o tempo de **economia/energia** (desligar tela em segundos) via `xset`.

## 📂 Apps diários

- **Luno Browser** (`Navegador` na dock): abas com `+`/`×` (`Ctrl+T`/`Ctrl+W`), botões
  voltar/avançar/recarregar/início, barra de endereço que abre sites direto ou pesquisa no
  DuckDuckGo, estrela `★` para favoritos (barra rápida) e downloads automáticos em
  `~/Downloads` com barra de progresso e botões **Abrir arquivo** / **Abrir pasta**.
  O **escudo** na barra mostra os bloqueios da página e permite ativar/desativar o
  bloqueador de anúncios/rastreadores só naquele site; o menu `⋮` traz **Nova janela
  anônima** (`Ctrl+Shift+N`), **Histórico** pesquisável (`Ctrl+H`, com **Limpar histórico**),
  **Ferramentas do desenvolvedor** (`F12`/`Ctrl+Shift+I`) e zoom (`Ctrl++`/`Ctrl+-`/`Ctrl+0`).
  Links de outros aplicativos abrem no Luno Browser.
- **Luno Code**: IDE com explorador, busca global, Git, terminal integrado (`Ctrl+\``),
  execução rápida (`F5`/▶) e paleta de comandos (`Ctrl+Shift+P`).
- **Luno Files** (`Super+E`): gerenciar arquivos, lixeira e restaurar. Duplo clique abre
  textos/código no **Luno Edit** e imagens/músicas/vídeos no **Luno Media**. Arquivos
  `.exe`/`.msi` abrem pelo **Luno EXE** (Wine; na primeira vez uma janela prepara o ambiente
  com `wineboot --init`); arquivos `.AppImage` recebem permissão de execução automaticamente
  e são executados no duplo clique. Com o botão direito: **Extrair aqui** (`.zip`, `.tar.gz`,
  `.tar.xz`), **Compactar em .zip** e **Abrir com Luno Code** (pastas e arquivos de texto).
- **Luno Edit**: editor com abas (`Ctrl+T`), salvar (`Ctrl+S`), salvar como (`Ctrl+Shift+S`),
  busca/substituição (`Ctrl+F`), numeração de linhas e cores de sintaxe.
- **Luno Media**: abre fotos (`+`, `-`, **Ajustar à tela**, **Girar 90°**, setas `←`/`→` e
  papel de parede em 1 clique) e toca MP3/WAV/OGG/MP4/MKV/WebM (`Espaço` play/pause).
- **Luno Terminal** (`Super+Enter`): terminal com abas (para quando quiser o terminal).
- **Luno Settings** (`Ajustes`): painel completo de configuração.
- **Luno Tasks** (`Ctrl+Shift+Esc`): desempenho e processos em tempo real.

## ❓ Precisa de ajuda?

Consulte o [README](../README.md) ou a [Home](./Home.md). Para problemas, abra uma issue
no repositório.
