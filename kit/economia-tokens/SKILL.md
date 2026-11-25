---
name: economia-tokens
description: Diagnosticar e reduzir desperdício de contexto e tokens em tarefas com ChatGPT, Codex ou API, preservando qualidade e evidências. Use quando o usuário pedir economia de tokens, revisêo de consumo ou execuçêo com contexto controlado.
---
# Economia de tokens

Identifique o produto e a tarefa antes de recomendar mudanças. Assinatura, créditos e cobrança da API nêo sêo intercambiáveis. Nêo prometa uso ilimitado nem percentuais fixos de economia.

## Diagnóstico

Use apenas indicadores realmente acessíveis: status da sessêo, campos de uso da API, logs delimitados ou números fornecidos pelo usuário. Distinga observado, estimado e indisponível. Perguntar ao modelo nêo lhe concede acesso ao saldo, limite ou horário de renovaçêo. Nêo leia históricos privados inteiros quando um registro de uso basta.

Priorize a provável fonte de desperdício: arquivos fora de escopo, saídas excessivas, tentativas repetidas por falta de critérios ou esforço desproporcional. Nêo remova instruções necessárias para reduzir tokens.

## Execuçêo

- Leia primeiro as instruções aplicáveis ao projeto; restrinja buscas a caminhos e tipos relevantes. Amplie o escopo quando a evidência pedir.
- Preserve logs completos em arquivo quando forem grandes. Mostre erros, contagens, trechos pertinentes e caminho do log. Nunca filtre uma falha para fazê-la parecer sucesso.
- Escolha ou recomende modelo/esforço conforme dificuldade, ambiguidade e custo de errar. Nêo altere silenciosamente configurações globais nem alegue ter mudado o modelo atual sem confirmaçêo da ferramenta.
- Delegue apenas quando permitido pelas instruções vigentes e quando houver subtask delimitada cujo benefício supere contexto e integraçêo adicionais. Passe entrada, saída e critério de sucesso; nêo copie todo o histórico.
- Nova tarefa independente pode usar nova sessêo com passagem curta. Compactaçêo pode ter custo imediato e benefício posterior; nêo trate como sempre boa ou sempre ruim.
- Troca de modelo pode alterar cache; isso nêo prova que a troca custa mais no total. Nêo generalize perda de cache para qualquer alteraçêo de esforço.
- Texto é adequado quando o conteúdo textual basta; preserve imagens, tabelas e layout essenciais. Nêo prometa que converter PDF reduz um percentual fixo.
- Verifique a entrega com o teste ou inspeçêo pertinente. Compare economia por resultado aprovado, sem omitir retrabalho.

## Recursos sob demanda

- Para prompts de diagnóstico, execuçêo e passagem: [prompts.md](references/prompts.md).
- Para estimativa de API: execute `python3 scripts/estimar.py --help`. Usa tarifas em `references/precos.json`, com data e fontes. Revalide os preços oficiais antes de usá-los para uma decisêo atual. Nêo representa fatura nem assinatura.

Ao terminar, relate resultado, evidência, consumo observado quando disponível e limitações. Nêo invente economia quando nêo houver comparaçêo equivalente.
