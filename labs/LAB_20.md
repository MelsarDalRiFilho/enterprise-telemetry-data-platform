# LAB 20 — Observabilidade ponta a ponta

**Tempo:** 4h. **Pré-requisito:** [LAB_19.md](LAB_19.md).

## Objetivo e teoria (45 min)

Investigar CloudWatch metrics/logs/alarms, Logs Insights, CloudTrail, OTel. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html

- https://opentelemetry.io/docs/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Adicionar log JSON com event_id/run_id/trace_id e stage sem segredo.

2. medir counts, error rate, lag, freshness, P95 por estágio e e2e.

3. configurar OTel local opcional, dashboard ops e runbook.

4. usar dimensões de baixa cardinalidade, não device_id para cada métrica CloudWatch.

### Entregáveis de código/artefatos sugeridos

- `observability/metrics.py`

- `observability/dashboard.json`

- `docs/runbook.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. CloudWatch log retention e alarmes em falha, IteratorAge, Firehose delivery, DLQ depth.

2. query Logs Insights para erros por stage.

3. CloudTrail auditoria admin distinta de logs de app.

## Testes e investigação (45 min)

1. Injetar falha proposital e recuperar, detectar atraso, testar alarm state local/real (quando aprovado).

2. procurar segredos nos logs.

3. confirmar p95 e timestamps.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Dashboard de ops, alerta de falha comprovado, runbook e métrica calculada com denominador; não confundir alarme infra com alerta de negócio.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- SLI/SLO/SLA?

- CloudWatch x CloudTrail?

- Quais tags causam cardinalidade alta?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_20.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
