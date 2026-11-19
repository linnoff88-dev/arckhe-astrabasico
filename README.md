# Astra BÃ¡sico

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


[Guia prÃ¡tico em portuguÃªs, espanhol e inglÃªs](https://inematds.github.io/astrabasico/guia/)

Roteiro completo em 22 cenas, prompts autorais, skill `economia-tokens` e calculadora local. Baseado no vÃ­deo indicado nas fontes, com correÃ§Ãµes e exemplos prÃ³prios.

**Estado dos vÃ­deos:** aulas completas em portuguÃªs, espanhol e inglÃªs, com 22 tÃ³picos ilustrados, avatar e voz do Nei e legendas. Assista no guia ou baixe os MP4 e SRT na [release v1.1.0](https://github.com/inematds/astrabasico/releases/tag/v1.1.0).

## Uso

```sh
python3 kit/economia-tokens/scripts/estimar.py --input 100000 --cached 90000 --output 2000
```

Resultado ilustrativo: US$ 0,29 com tarifas datadas de 20/09/2026. NÃ£o mede uma conta ou assinatura. Confira as fontes antes de usar tarifas.

Leia [o kit](kit/COMO-USAR.md), [as fontes e correÃ§Ãµes](docs/FONTES-E-CORRECOES.md) e os roteiros em `docs/`.

## ComposiÃ§Ã£o visual

`video/index.html` Ã© a composiÃ§Ã£o HyperFrames com duraÃ§Ãµes provisÃ³rias. `video/previa-visual-pt.mp4` apresenta as 22 cenas em 132 segundos, sem Ã¡udio. Para regenerar o HTML portuguÃªs: `python3 scripts/build_video.py`. A guia Ã© gerada com `python3 scripts/build_guide.py`.

VersÃ£o 1.1.0.

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>