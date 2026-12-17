# LAB 16 — Alertas e mensageria

**Tempo:** 4h. **Pré-requisito:** [LAB_15.md](LAB_15.md).

## Objetivo e teoria (45 min)

Investigar EventBridge, SNS, SQS, DLQ, hysteresis, idempotência. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html

- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar engine temp>105 por 3 amostras, resolve<=100 por 3, cooldown configurável, estado OPEN/ACK/RESOLVED.

2. persistir alert_id e transições.

3. adaptador fila local com ack/retry/dead-letter.

4. separar alert queue e update queue.

### Entregáveis de código/artefatos sugeridos

- `alerts/engine.py`

- `alerts/queue.py`

- `tests/test_alerts.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar EventBridge rule, SQS+DLQ com redrive/visibility timeout, SNS opcional (endpoint autorizado).

2. Lambda envia candidatos e eventos snapshot via Streams para fila.

3. conferir IAM e filtros.

4. sem mensagens para terceiros.

## Testes e investigação (45 min)

1. Teste série 106,107,108,104,99,98,97.

2. abre uma vez após 3, resolve após 3 baixas.

3. simular redelivery e poison message.

4. verificar DLQ e replay controlado.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Alertas únicos com audit trail, consumidor tolera duplicação e falhas; política DLQ documentada.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- SQS x SNS x EventBridge?

- Por que visibility timeout?

- Como evitar tempestade de alertas?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_16.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
