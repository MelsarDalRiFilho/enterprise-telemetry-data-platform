# LAB 09 — Glue Catalog e Athena

**Tempo:** 4h. **Pré-requisito:** [LAB_08.md](LAB_08.md).

## Objetivo e teoria (45 min)

Investigar catálogo, crawlers, DDL, SerDe, Athena workgroups. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/glue/latest/dg/catalog-and-crawler.html

- https://docs.aws.amazon.com/athena/latest/ug/what-is.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar DDL Bronze JSONL e staging Parquet com tipos e prefixos precisos.

2. implementar versão DuckDB local das consultas count por tenant/day, min/max, amostra aninhada.

3. registrar dialect differences e consultas parametrizadas por data.

### Entregáveis de código/artefatos sugeridos

- `analytics/sql/bronze.sql`

- `analytics/query.py`

- `tests/test_queries.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar database Glue e tabelas via DDL explícito (crawler opcional dedicado), workgroup Athena engine 3 com output separado e limites.

2. aws athena start-query-execution/get-query-execution.

3. conferir bytes e status.

## Testes e investigação (45 min)

1. Comparar total e agregações DuckDB x fixtures, excluir prefixos de quarentena.

2. em AWS validar partitions, bytes escaneados e erro SQL.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Consultas reproduzíveis com partições, nenhuma saída Athena misturada ao lake; contagem consistente.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Glue Catalog x S3?

- Quando crawler é inadequado?

- LIMIT reduz bytes sempre?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_09.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
