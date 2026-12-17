# LAB 03 — Python concorrência e simulador

**Tempo:** 4h. **Pré-requisito:** [LAB_02.md](LAB_02.md).

## Objetivo e teoria (45 min)

Investigar asyncio, filas bounded, Pydantic, logging, Boto3, backoff. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.python.org/3/library/asyncio.html

- https://boto3.amazonaws.com/v1/documentation/api/latest/index.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar CLI --devices --rate --duration --seed --mode, limiter global, fila bounded e cancelamento gracioso.

2. eventos com boot_id e sequence.

3. injetar duplicatas/atrasos/desordem/falhas via seed.

4. implementar métricas e log JSON sem payload sensível.

5. persistir spool e reusar event_id.

### Entregáveis de código/artefatos sugeridos

- `simulators/loadgen.py`

- `schemas/validation.py`

- `tests/test_loadgen.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Somente após aprovação usar publisher do lab02 com 1–5 devices e teto global.

2. comparar local vs cloud.

3. não criar credencial por tarefa sem controle.

## Testes e investigação (45 min)

1. pytest -q: mesmos seeds geram mesmas medições, filas não crescem ilimitadas, stop encerra tarefas, timeout/retry bounded.

2. teste local 100/s por 60s e contar gerados/confirmados/spooled.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Relatório de reconciliação sem perdas não explicadas; CLI rejeita carga cloud acima do teto.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Quando asyncio ajuda?

- O que é backpressure?

- Como dimensionar spool offline?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_03.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
