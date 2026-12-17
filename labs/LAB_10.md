# LAB 10 — PySpark ETL Bronze→Silver

**Tempo:** 4h. **Pré-requisito:** [LAB_09.md](LAB_09.md).

## Objetivo e teoria (45 min)

Investigar DataFrames, schema explícito, shuffle, joins, skew, DQ. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://spark.apache.org/docs/latest/api/python/

- https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Configurar Java/Spark compatíveis com Glue escolhido em venv ou container.

2. ler Bronze e aplicar schema, flatten, validação de unidades/identity, quarentena com reason codes, dedup estável por tenant+event_id.

3. gravar stage atomicamente.

4. inspecionar explain e partições.

5. manter dados tardios.

### Entregáveis de código/artefatos sugeridos

- `pipelines/silver/job.py`

- `tests/test_silver.py`

- `infra/glue_stack.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Subir script Glue Job mínimo com timeout e workers compatíveis, role S3/Catalog mínima.

2. disparar uma execução autorizada com argumentos de prefixo/data.

3. coletar CloudWatch.

## Testes e investigação (45 min)

1. pytest com Spark local: inválidos→quarentena, duplicate count, conflitantes, late, UTC, isolamento tenant.

2. reconciliar input=valid unique+duplicates+quarantine.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Silver único por evento e sem invalid; logs de qualidade por execução; plano Spark explicado.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Shuffle x narrow transformation?

- Como tratar skew?

- Por que não inferir schema em produção?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_10.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
