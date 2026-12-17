# LAB 11 — Iceberg e cargas incrementais

**Tempo:** 4h. **Pré-requisito:** [LAB_10.md](LAB_10.md).

## Objetivo e teoria (45 min)

Investigar ACID, snapshots, MERGE, evolution, compactação. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-format-iceberg.html

- https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg-merge-into.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar staging dedup e upsert local DuckDB como referência.

2. opcional Spark+Iceberg runtime compatível.

3. modelo de watermark de chegada com overlap, reprocessar late por partição, manter manifesto e run_id.

4. documentar concorrência, snapshot expiration, schema evolution.

### Entregáveis de código/artefatos sugeridos

- `pipelines/silver/incremental.py`

- `analytics/sql/merge.sql`

- `tests/test_incremental.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Glue + Iceberg catálogo e configuração oficial da versão.

2. Athena engine 3 MERGE INTO tabela Iceberg por tenant+event_id, source dedup.

3. usar bucket controlado e consultar snapshot.

4. não rodar VACUUM em dados compartilhados.

## Testes e investigação (45 min)

1. Executar incremental 2x com mesmo input.

2. inserir late e novo campo compatível.

3. comparar contagens, validar ausência de duplicata e preservar histórico.

4. simular falha antes de commit.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Merge idempotente no local; prova ACID real apenas se Iceberg executado; ADR Parquet vs Iceberg.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- O que Iceberg adiciona ao Parquet?

- Como lidar com concorrência?

- Bookmark elimina necessidade de idempotência?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_11.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
