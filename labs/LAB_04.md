# LAB 04 — Kinesis Data Streams

**Tempo:** 4h. **Pré-requisito:** [LAB_03.md](LAB_03.md).

## Objetivo e teoria (45 min)

Investigar shards, partition key, retenção, ordering, replay, on-demand x provisioned, MSK. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/streams/latest/dev/introduction.html

- https://docs.aws.amazon.com/iot/latest/developerguide/kinesis-rule-action.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar interface EventStream com fila/log local persistente e dois consumidores com offsets próprios.

2. particionar por tenant+device.

3. criar producer Boto3 PutRecords com retry apenas falhados e idempotência lógica.

4. simular hot key e replay.

5. dimensionar 2000 eventos/s e picos com quotas oficiais.

### Entregáveis de código/artefatos sugeridos

- `ingestion/stream.py`

- `infra/kinesis_stack.py`

- `tests/test_stream.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar stream pequeno aprovado pelo CDK e regra IoT Kinesis (role PutRecord só no stream).

2. aws kinesis describe-stream-summary.

3. publicar amostra e ler com consumidor limitado.

4. comparar EFO e polling.

## Testes e investigação (45 min)

1. Tentar uma falha parcial de batch mock, verificar que só falhados voltam.

2. consumidores A/B recebem todos IDs.

3. duplicatas não somem do Bronze.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Dois consumidores independentes e replay demonstrado; diagrama/capacidade; sem throttle infinito.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- SQS x Kinesis?

- Como hot shard surge?

- O que ordering por shard não garante?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_04.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
