# LAB 19 — BI e analytics histórico

**Tempo:** 4h. **Pré-requisito:** [LAB_18.md](LAB_18.md).

## Objetivo e teoria (45 min)

Investigar Athena, Gold, QuickSight, Redshift, camada semântica. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/athena/latest/ug/what-is.html

- https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html

- https://aws.amazon.com/quicksight/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar dashboard histórico a partir de Gold via endpoint cacheado e DuckDB: distância/dia, ativo, custo manutenção e temperatura.

2. documentar KPIs, unidade, janela, freshness.

3. comparar QuickSight/Power BI e Redshift.

4. limitar filtros e queries.

### Entregáveis de código/artefatos sugeridos

- `analytics/kpi.md`

- `apps/web/history/`

- `tests/test_kpi.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Athena consultada com workgroup.

2. opcional QuickSight/BI com dataset pequeno e orçamento aprovado, sem assinatura presumida.

3. Redshift só arquitetura ou POC separada.

## Testes e investigação (45 min)

1. Comparar KPI da tela com SQL manual.

2. aplicar filtros data/tenant e reconcile.

3. testar dia sem dados (N/A, não zero quando desconhecido).

4. verificar tamanho/latência de consulta.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Painel histórico consistente com Gold, dicionário KPI e decisão BI, evidência de consulta.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- OLAP x OLTP?

- Quando usar Redshift?

- Freshness x accuracy?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_19.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
