# LAB 12 — ERP, APIs e CDC

**Tempo:** 4h. **Pré-requisito:** [LAB_11.md](LAB_11.md).

## Objetivo e teoria (45 min)

Investigar RDS, DMS, CDC, SCD2, integração segura. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html

- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Subir PostgreSQL local ou SQLite com fixtures assets e maintenance.

2. simular snapshot e alterações I/U/D com envelope canônico e sequence.

3. extrair incremental com checkpoint, converter SCD2 por validade sem sobreposição, juntar telemetria por tenant+asset as-of.

4. demonstrar API ingest mock com paginação/retry.

### Entregáveis de código/artefatos sugeridos

- `integrations/erp.py`

- `pipelines/silver/dim_asset.py`

- `tests/test_erp.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Estudar DMS source/target e prerequisites de log replication.

2. POC RDS/DMS→S3 só se recursos/preço liberados.

3. adaptar formatos DMS reais para envelope, sem dar public access ao DB.

## Testes e investigação (45 min)

1. Testar update, delete, replay, late ERP, órfãos, mesmo asset_id entre tenants.

2. validar vigência antes/depois e dedup por chave.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Integração corporativa reproducível e joins sem vazamento; órfãos contabilizados; CDC mock explicitamente rotulado.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- CDC x snapshot?

- Como preservar deletes?

- Por que join as-of?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_12.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
