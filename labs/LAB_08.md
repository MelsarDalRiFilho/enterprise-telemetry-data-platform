# LAB 08 — Data Lake e Parquet

**Tempo:** 4h. **Pré-requisito:** [LAB_07.md](LAB_07.md).

## Objetivo e teoria (45 min)

Investigar Medallion, PyArrow, compressão, partitions, metadata. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://arrow.apache.org/docs/python/parquet.html

- https://parquet.apache.org/docs/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Ler Bronze gzip com PyArrow/Pandas.

2. normalizar estrutura e escrever amostra Parquet tipada em staging separado.

3. comparar tamanho e leitura por coluna com JSON.

4. criar layout Silver por event_date, manifest e compactação local.

5. não sobrescrever Bronze.

### Entregáveis de código/artefatos sugeridos

- `pipelines/silver/parquet_demo.py`

- `evidence/parquet.md`

- `tests/test_parquet.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Verificar prefixos/bucket autorizados, upload pequeno via aws s3 cp.

2. configurar lifecycle só no lab e confirmar inventário.

3. alternativa local se bucket bloqueado.

## Testes e investigação (45 min)

1. Contagem, tipos e valores iguais antes/depois, comparação bytes e projeção de coluna.

2. partições corretas UTC.

3. revisar arquivos pequenos.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Bronze intacto; Parquet legível e resultados equivalentes; relatório comparativo com tamanho real.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Formato de arquivo x formato de tabela?

- Por que reduzir small files?

- Como particionar?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_08.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
