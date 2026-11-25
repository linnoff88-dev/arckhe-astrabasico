# Kit prêÂ¡tico ê¢â¬â Economia de tokens

Instale a pasta `economia-tokens` em `~/.codex/skills/` (revise qualquer instalaêÂ§êÂ£o existente antes de substituir). Em uma nova sessêÂ£o do Codex, use:

```text
$economia-tokens FaêÂ§a um diagnêÂ³stico desta tarefa e execute com contexto controlado: [objetivo].
```

NêÂ£o altera o modelo ou a cobranêÂ§a. NêÂ£o garante economia percentual. O agente continua sujeito êÂ s permissêÂµes do ambiente.

## Prompts sem instalar nada

Abra `economia-tokens/references/prompts.md`. HêÂ¡ diagnêÂ³stico, execuêÂ§êÂ£o e passagem de sessêÂ£o. SêÂ£o prompts autorais ARCKHê, nêÂ£o os prompts originais do vêÂ­deo citado.

## Calculadora local

Na pasta deste kit:

```bash
python3 economia-tokens/scripts/estimar.py --input 100000 --cached 90000 --output 2000
```

Resultado esperado: **US$ 0,29**, usando as tarifas datadas fornecidas. `--input` inclui os tokens em cache. A saêÂ­da deve incluir todos os tokens faturêÂ¡veis, inclusive raciocêÂ­nio quando aplicêÂ¡vel. Se nêÂ£o sabe quantos tokens atingiram cache, use zero para esse campo; nêÂ£o presuma acerto.

O JSON de preêÂ§os êÂ© editêÂ¡vel e registra data e fonte. Confira as tarifas oficiais antes de uma decisêÂ£o de gasto. Esta calculadora nêÂ£o mede sua sessêÂ£o, nêÂ£o lêÂª sua conta e nêÂ£o usa API.

## ExercêÂ­cio de comparaêÂ§êÂ£o

Escolha duas tarefas equivalentes, registre modelo/esforêÂ§o, consumo observado e critêÂ©rio de qualidade. Mude uma variêÂ¡vel. Compare tambêÂ©m retrabalho. Sem mediêÂ§êÂ£o comparêÂ¡vel, registre a economia como desconhecida.
