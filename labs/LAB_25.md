# LAB 25 — Risco de falha e validação

**Tempo:** 4h. **Pré-requisito:** [LAB_24.md](LAB_24.md).

## Objetivo e teoria (45 min)

Investigar classificação, Random Forest, XGBoost comparativo, PR-AUC. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://scikit-learn.org/stable/modules/ensemble.html

- https://scikit-learn.org/stable/modules/model_evaluation.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar label de falha em horizonte futuro com maintenance sintética e janela clara.

2. baseline prevalence/logistic, RandomForest com class weights.

3. avaliar temporal holdout, PR-AUC (average precision), precision/recall e F1, por tipo de ativo.

4. separar tuning/test e registrar calibration como opcional.

### Entregáveis de código/artefatos sugeridos

- `ml/failure_model.py`

- `evidence/model_eval.md`

- `tests/test_failure_model.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Sem recursos cloud obrigatórios.

2. opcional guardar model card e métricas no S3 lab autorizado.

3. estudar SageMaker training.

## Testes e investigação (45 min)

1. Teste de leakage, classes raras, reproducibilidade, comparação com baseline.

2. se sem exemplos positivos, declarar avaliação inconclusiva.

3. não chamar score de risco calibrado.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Modelo experimental e relatório honestos, sem prometer predição real ou decisão de segurança.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- PR-AUC x ROC-AUC em classe rara?

- Drift?

- Por que não usar custo futuro?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_25.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
