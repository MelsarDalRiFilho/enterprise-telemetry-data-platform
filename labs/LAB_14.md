# LAB 14 — Qualidade, orquestração e governança

**Tempo:** 4h. **Pré-requisito:** [LAB_13.md](LAB_13.md).

## Objetivo e teoria (45 min)

Investigar Glue DQ, Step Functions, Data Catalog, Lake Formation, backfill. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html

- https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html

- https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar DAG local validate→silver→gold com run_id, checkpoints, retries bounded, backfill de data e gate DQ: uniqueness 100%, required 100% na Silver, quarantine rate report.

2. validar permissions matrix (tenant reader, engineer, auditor).

3. escrever ADR orchestrator.

### Entregáveis de código/artefatos sugeridos

- `pipelines/orchestrate.py`

- `docs/lineage.md`

- `tests/test_orchestration.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar Step Functions workflow curto aprovado com Glue sync e catch, timeout.

2. Glue DQ rule set/monitoring se disponível.

3. Lake Formation grants somente em db lab, comparar IAM e LF.

## Testes e investigação (45 min)

1. Simular falha Silver e impedir Gold.

2. retry/backfill duas vezes.

3. comparar output checksum ou agregações estáveis.

4. teste deny em acesso cross tenant local.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Runbook, DQ e relatório W2 completos; lineage simples e contagem de quarentena; AWS status declarado.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Qualidade de dado x observabilidade?

- IAM x Lake Formation?

- Quando usar MWAA?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_14.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
