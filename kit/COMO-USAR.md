# Kit prÃ¡tico â€” Economia de tokens

Instale a pasta `economia-tokens` em `~/.codex/skills/` (revise qualquer instalaÃ§Ã£o existente antes de substituir). Em uma nova sessÃ£o do Codex, use:

```text
$economia-tokens FaÃ§a um diagnÃ³stico desta tarefa e execute com contexto controlado: [objetivo].
```

NÃ£o altera o modelo ou a cobranÃ§a. NÃ£o garante economia percentual. O agente continua sujeito Ã s permissÃµes do ambiente.

## Prompts sem instalar nada

Abra `economia-tokens/references/prompts.md`. HÃ¡ diagnÃ³stico, execuÃ§Ã£o e passagem de sessÃ£o. SÃ£o prompts autorais ARCKHÉ, nÃ£o os prompts originais do vÃ­deo citado.

## Calculadora local

Na pasta deste kit:

```bash
python3 economia-tokens/scripts/estimar.py --input 100000 --cached 90000 --output 2000
```

Resultado esperado: **US$ 0,29**, usando as tarifas datadas fornecidas. `--input` inclui os tokens em cache. A saÃ­da deve incluir todos os tokens faturÃ¡veis, inclusive raciocÃ­nio quando aplicÃ¡vel. Se nÃ£o sabe quantos tokens atingiram cache, use zero para esse campo; nÃ£o presuma acerto.

O JSON de preÃ§os Ã© editÃ¡vel e registra data e fonte. Confira as tarifas oficiais antes de uma decisÃ£o de gasto. Esta calculadora nÃ£o mede sua sessÃ£o, nÃ£o lÃª sua conta e nÃ£o usa API.

## ExercÃ­cio de comparaÃ§Ã£o

Escolha duas tarefas equivalentes, registre modelo/esforÃ§o, consumo observado e critÃ©rio de qualidade. Mude uma variÃ¡vel. Compare tambÃ©m retrabalho. Sem mediÃ§Ã£o comparÃ¡vel, registre a economia como desconhecida.
