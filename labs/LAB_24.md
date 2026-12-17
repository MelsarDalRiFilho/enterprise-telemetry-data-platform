# LAB 24 — Detecção de anomalias

**Tempo:** 4h. **Pré-requisito:** [LAB_23.md](LAB_23.md).

## Objetivo e teoria (45 min)

Investigar baseline robusto, Isolation Forest, score, threshold. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://scikit-learn.org/stable/modules/outlier_detection.html

- https://scikit-learn.org/stable/modules/model_evaluation.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar gerador de séries normais/perturbações rotuladas sintéticas, baseline z-score robusto/limiar físico didático, pipeline sklearn IsolationForest fit normal train.

2. selecionar threshold validation, avaliar test e report precision/recall/F1.

3. persistir model artifact confiável com metadados.

4. inferir batch.

### Entregáveis de código/artefatos sugeridos

- `ml/anomaly.py`

- `ml/model_card.md`

- `tests/test_anomaly.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Opcional guardar artifacts/resultados em S3 prefixo ML lab, criptografado.

2. não publicar modelo externamente.

## Testes e investigação (45 min)

1. Seed fixa, split temporal, avaliar false positives por regime, testar anomalia injetada e ausência de features.

2. comparar baseline e modelo sem exigir vitória.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Relatório com confusion matrix, scores e limiar, versionamento; distinguir anomalia de qualidade inválida.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Score é probabilidade?

- Como threshold influencia falsos positivos?

- Por que treinar com normal?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_24.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
