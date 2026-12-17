# LAB 22 — Python Data Science e EDA

**Tempo:** 4h. **Pré-requisito:** [LAB_21.md](LAB_21.md).

## Objetivo e teoria (45 min)

Investigar Pandas, NumPy, estatística, distribuição, missing, correlação. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://pandas.pydata.org/docs/

- https://numpy.org/doc/stable/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Usar Silver/Gold ou fixtures ampliadas sintéticas.

2. notebook/script calcula quantis, missingness, outliers, correlação por regime/asset, plots e distribuição.

3. distinguir capacidade de dado e semântica.

4. registrar seed, versão e dicionário.

### Entregáveis de código/artefatos sugeridos

- `ml/eda.ipynb`

- `ml/eda.py`

- `evidence/eda.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Opcional consulta Athena para extrair amostra Gold pequena, sem notebook gerenciado persistente.

2. salvar Parquet local.

## Testes e investigação (45 min)

1. Testar distribuição e counts, tratar missing sem imputar futuro, comparar grupos.

2. executar notebook from scratch ou script reproduzível.

3. inspeção de plots.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Relatório EDA com 3 gráficos, hipóteses/limitações e qualidade; nenhum dado sensível.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Correlação é causalidade?

- Quando usar mediana?

- Por que segmentar por carga?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_22.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
