# LAB 13 — SQL avançado e Gold

**Tempo:** 4h. **Pré-requisito:** [LAB_12.md](LAB_12.md).

## Objetivo e teoria (45 min)

Investigar CTEs, LAG, windows, SCD, dimensões, métricas. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/athena/latest/ug/functions.html

- https://duckdb.org/docs/stable/sql/window_functions

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar fact_telemetry, fact_maintenance e dim_asset.

2. SQL daily count, média/máxima temperatura, distância com LAG e gap/reset, custos mensais.

3. usar agregações independentes antes de juntar fatos para não multiplicar custos.

4. views por tenant.

5. demonstrar EXPLAIN.

### Entregáveis de código/artefatos sugeridos

- `analytics/sql/gold.sql`

- `pipelines/gold/build.py`

- `tests/test_gold.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Executar em Athena engine 3 via workgroup e CTAS/INSERT apenas prefixo Gold exclusivo.

2. comparar DuckDB.

3. revisar modelagem Redshift sem provisionar.

## Testes e investigação (45 min)

1. Fixtures pequenas calculadas manualmente: odômetros 10,12,11,14 -> 2+0+3=5 sob regra reset simplificada.

2. custos não duplicam.

3. dedup e limites de dia/tenant.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] SQL entregue com expected results, grain e unidades; reset/gap explicitados; Gold reconciliado à Silver.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Por que não somar fact_telemetry com fact_maintenance direto?

- LAG x SUM OVER?

- Como otimizar Athena?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_13.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
