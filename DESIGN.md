---
name: Astra BÃ¡sico
description: Guia educativo ARCKHÉ para compreender contexto e consumo e simular custos.
colors:
  bg: "#0c0c10"
  bg2: "#14141b"
  card: "#16161e"
  line: "#272730"
  txt: "#e9e9ee"
  mut: "#9a9aa6"
  amb: "#E2A23B"
  amb2: "#f0c070"
  sky: "#38bdf8"
  pro: "#cbd5e1"
  button-text: "#1a1206"
  light-bg: "#f6f7f9"
  light-bg2: "#eceef2"
  light-card: "#ffffff"
  light-line: "#e1e3ea"
  light-txt: "#1a1a22"
  light-mut: "#5b5b68"
  light-amb: "#b9791d"
  light-amb-text: "#965b10"
  light-amb2: "#a16207"
  light-sky: "#0369a1"
  light-pro: "#b45309"
typography:
  display:
    fontFamily: "Sora, sans-serif"
    fontSize: "clamp(2.2rem,5vw,3.5rem)"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-.025em"
  headline:
    fontFamily: "Sora, sans-serif"
    fontSize: "clamp(1.5rem,3.4vw,2.1rem)"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-.02em"
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "16px"
    lineHeight: 1.65
  label:
    fontFamily: "Sora, sans-serif"
    fontSize: ".72rem"
    fontWeight: 600
    letterSpacing: ".14em"
  code:
    fontFamily: "JetBrains Mono, monospace"
    fontSize: ".86rem"
    lineHeight: 1.6
rounded:
  input: "8px"
  button: "10px"
  code: "12px"
  card: "14px"
  hero: "16px"
spacing:
  compact: "8px"
  control: "12px"
  grid: "16px"
  card: "20px"
  gutter: "22px"
  hero-gap: "40px"
  section: "62px"
components:
  button-primary:
    backgroundColor: "{colors.amb}"
    textColor: "{colors.button-text}"
    rounded: "{rounded.button}"
    padding: ".6em 1.05em"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.txt}"
    rounded: "{rounded.button}"
    padding: ".6em 1.05em"
  input:
    backgroundColor: "{colors.bg2}"
    textColor: "{colors.txt}"
    rounded: "{rounded.input}"
    padding: "12px"
  card:
    backgroundColor: "{colors.card}"
    rounded: "{rounded.card}"
    padding: "20px"
---

# Design System: Astra BÃ¡sico

## Overview

**Creative North Star: "ARCKHÉ dark Ã¢mbar"**

A identidade Ã© a do padrÃ£o projetos-landing-guia: ARCKHÉ dark Ã¢mbar com tema claro opcional, Sora, Inter e JetBrains Mono. O guia privilegia leitura (Read); a calculadora acrescenta uma operaÃ§Ã£o delimitada (Operate). A documentaÃ§Ã£o registra o cÃ³digo existente, sem propor outra identidade.

**Key Characteristics:**
- Ã‚mbar para identidade e aÃ§Ã£o; azul para ARCKHÉ AI e foco.
- Leitura por seÃ§Ãµes, tÃ³picos expansÃ­veis e cÃ³digo com quebra de linha.
- Tema escuro inicial e claro persistido localmente.

## Colors

O Ã¢mbar organiza a marca e a aÃ§Ã£o sobre superfÃ­cies quase pretas; o tema claro usa papel cinza e superfÃ­cies brancas. Os valores normativos estÃ£o no frontmatter, extraÃ­dos de `scripts/guide-style.css` e dos complementos em `scripts/build_guide.py`.

`bg`, `bg2`, `card` e `line` definem fundo, superfÃ­cie secundÃ¡ria, cartÃ£o e divisÃ³ria. `txt` Ã© texto principal e `mut` Ã© secundÃ¡rio. `amb` permanece como preenchimento de botÃµes; `amb-text` acompanha `amb` no escuro e usa `light-amb-text` no claro para texto e links. `sky` identifica ARCKHÉ AI e o foco; `pro` identifica PRO. Os tokens prefixados com `light-` correspondem Ã s substituiÃ§Ãµes de `body.light`.

## Typography

Sora nos tÃ­tulos, marca, rÃ³tulos e links de aÃ§Ã£o; Inter no texto; JetBrains Mono nos prompts e comandos. O corpo usa 16px/1.65; tÃ­tulo de hero e tÃ­tulos de seÃ§Ã£o sÃ£o fluidos conforme o frontmatter. A introduÃ§Ã£o do hero usa 1.18rem e 34ch; explicaÃ§Ãµes dos tÃ³picos tÃªm largura mÃ¡xima de 78ch. Resumos expansÃ­veis usam Sora em 1.12rem. RÃ³tulos `.chip` sÃ£o pequenos, em caixa alta com espaÃ§amento entre letras. O botÃ£o de cÃ¡lculo herda a fonte do corpo pela regra geral de `button`; links `.btn` conservam Sora.

## Layout

ContÃªiner de 1160px com margens automÃ¡ticas e 22px laterais. Hero em duas colunas 1.1fr/.9fr, vÃ£o de 40px e 74px verticais; abaixo de 780px vira uma coluna com 48px verticais. SeÃ§Ãµes usam 62px verticais e divisÃ³rias. NavegaÃ§Ã£o sticky com 60px e Ã¢ncoras compensadas por `scroll-margin-top:70px`.

A calculadora usa quatro colunas, duas atÃ© 820px e uma atÃ© 540px. Links secundÃ¡rios da navegaÃ§Ã£o somem atÃ© 760px; atÃ© 620px a navegaÃ§Ã£o permite quebra e usa 16px laterais. Passos tÃªm coluna numerada de 46px e texto flexÃ­vel. Prompts e comandos quebram linhas longas para caber no celular.

## Elevation & Depth

As superfÃ­cies se distinguem por tom e bordas de 1px. A imagem do hero tem sombra `0 30px 80px -30px #000`. O hero inclui brilho radial Ã¢mbar decorativo; o tema claro reduz sua opacidade. A navegaÃ§Ã£o escura usa transparÃªncia e `backdrop-filter:blur(12px)`; a clara usa o fundo do tema. NÃ£o hÃ¡ animaÃ§Ã£o contÃ­nua: apenas rolagem suave, desativada em `prefers-reduced-motion:reduce`.

## Shapes

Cantos de 8px em inputs, 10px em botÃµes e alternador de tema, 12px nos blocos de cÃ³digo e nÃºmeros de passos, 14px em cartÃµes e vÃ­deo, 16px na imagem do hero. Pills do rodapÃ© tÃªm raio de 999px. Os tÃ³picos sÃ£o linhas expansÃ­veis com divisÃ³ria inferior, sem cartÃµes elevados individuais.

## Components

- **NavegaÃ§Ã£o:** marca Astra BÃ¡sico, ARCKHÉ AI/PRO, links de seÃ§Ã£o e alternador de tema. Links de seÃ§Ã£o mudam de texto secundÃ¡rio para principal no hover. ARCKHÉ AI/PRO aumentam brilho no hover. O tema persiste em `localStorage` sob `astrabasico-theme`.
- **Idiomas:** links PortuguÃªs, EspaÃ±ol e English; o idioma atual usa `aria-current="page"` e sublinhado com deslocamento de 6px. Cada idioma contÃ©m 22 tÃ³picos completos e roteiro correspondente.
- **AÃ§Ãµes:** aÃ§Ã£o primÃ¡ria Ã¢mbar e download ghost com borda. Padding `.6em 1.05em`. Foco global: contorno de 3px em `sky`, afastado 4px. O alternador de tema muda a borda para Ã¢mbar no hover.
- **TÃ³picos:** `details`/`summary` nativos, padding vertical de 22px, texto integral e nota final; abertura independente por tÃ³pico.
- **Calculadora:** quatro inputs numÃ©ricos rotulados para entrada, cache, escrita e saÃ­da; botÃ£o de cÃ¡lculo e `output` com `aria-live="polite"`. CÃ¡lculo estÃ¡tico no navegador, sem API, com parcelas e mensagem de faixa; entradas invÃ¡lidas substituem o resultado por mensagem textual. NÃ£o representa cobranÃ§a nem limite da assinatura.
- **Prompts e kit:** prompts em blocos de cÃ³digo e passos numerados; ZIP baixÃ¡vel sem conta. Python Ã© necessÃ¡rio apenas para executar a calculadora local do kit.
- **VÃ­deo:** player nativo com controles, poster e `preload="metadata"`; largura total, altura mÃ¡xima de 650px. O arquivo disponÃ­vel Ã© prÃ©via silenciosa PT de 132 segundos e 22 cenas. Avatar e narraÃ§Ã£o finais PT/ES/EN continuam pendentes.
- **CartÃµes:** a folha base contÃ©m `.card` para superfÃ­cies de apoio com borda e padding de 20px; nÃ£o converte os tÃ³picos da pÃ¡gina atual em cartÃµes.

## Do's and Don'ts

- Do preservar a identidade ARCKHÉ e os links ARCKHÉ AI e PRO.
- Do distinguir o Ã¢mbar de fundo de botÃ£o do Ã¢mbar de texto no tema claro.
- Do manter rÃ³tulos, foco visÃ­vel, conteÃºdo completo dos tÃ³picos e erros da calculadora legÃ­veis.
- Do identificar a prÃ©via como silenciosa em PT e os vÃ­deos finais como pendentes.
- Don't prometer economia garantida, franquia ilimitada ou consulta de cobranÃ§a real.
- Don't descrever roteiros PT/ES/EN como vÃ­deos finais disponÃ­veis.
- Don't esconder evidÃªncias, ressalvas ou a composiÃ§Ã£o do custo simulado.
