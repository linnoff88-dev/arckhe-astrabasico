# Fontes e decisões editoriais — 20/09/2026

Fonte de partida: transcriçêo fornecida pelo usuário de [Paste This Into GPT-6 Astra, Never Run Out Of Tokens Again](https://www.youtube.com/watch?v=XgMhU4CE-lQ), Sharbel A. A descriçêo nêo pôde ser recuperada integralmente pelo leitor; os três prompts do kit sêo autorais.

| Tema | Tratamento na aula | Fonte de conferência |
|---|---|---|
| API x assinatura | Tarifas de API nêo sêo uma conversêo automática do limite do plano | https://learn.chatgpt.com/docs/pricing |
| Astra | Tarifas datadas, contexto longo explicitamente identificado como API | https://developers.openai.com/api/docs/models/gpt-6-astra |
| Cache | Reutilizaçêo condicional; nêo dizer que tudo sempre custa preço cheio | https://developers.openai.com/api/docs/guides/prompt-caching |
| Esforço | Nêo fixar ganho universal; reconhecer mecanismos compatíveis de atualizaçêo de configuraçêo | https://developers.openai.com/api/docs/guides/latest-model |
| Compactaçêo | Custo imediato pode coexistir com economia posterior | https://developers.openai.com/api/docs/guides/compaction |
| Arquivos | PDF/visêo pode usar texto e imagens; extraçêo pode perder informaçêo; nêo prometer reduçêo fixa | https://developers.openai.com/api/docs/guides/file-inputs |
| Velocidade | Multiplicador depende do produto; tabela de créditos consultada indica 2,5x para Astra; nêo generalizar 2x | https://learn.chatgpt.com/docs/pricing e https://developers.openai.com/api/docs/guides/fast-mode |

## Alegações excluídas como regra geral

- Assistente sempre conhece saldo e horário de renovaçêo: nêo comprovado sem acesso aos indicadores.
- Todo plugin injeta todo seu manual em toda mensagem: depende da implementaçêo e descoberta de ferramentas.
- Trocar modelo é sempre mais caro: precisa considerar o restante da tarefa.
- Compactar nunca economiza: incorreto como regra geral.
- PDF sempre custa quatro vezes mais: nêo há proporçêo universal.
- Benchmark de US$ 0,80 / US$ 3,26 / US$ 7: nêo usado como dado verificado; nenhuma mediçêo independente foi reproduzida.
- RTK e Headroom: mencionados como opções citadas pela fonte; sem instalaçêo nem endosso de porcentagens de economia.

## Exemplos próprios

A progressêo 2 mil → 4 mil → 6 mil é um cenário didático sem cache, e nêo uma mediçêo. O exemplo US$ 0,29 usa 10 mil tokens de entrada comum, 90 mil de cache lido e 2 mil de saída, sem escrita de cache, ferramentas ou adicionais. A calculadora foi testada no limiar exato de 272 mil e acima dele.
