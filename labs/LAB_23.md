# LAB 23 — Séries temporais e features

**Tempo:** 4h. **Pré-requisito:** [LAB_22.md](LAB_22.md).

## Objetivo e teoria (45 min)

Investigar rolling, lags, resampling, leakage, feature store. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://pandas.pydata.org/docs/user_guide/window.html

- https://scikit-learn.org/stable/common_pitfalls.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Gerar janelas causais por tenant+asset, 5min rolling mean/std/max, lag, slope, missing ratio e runtime.

2. rótulo sintético falha próxima janela baseado em manutenção posterior (label apenas), criar splits temporais com gap e fit preprocessing só train.

3. validar origem e timestamp.

### Entregáveis de código/artefatos sugeridos

- `ml/features.py`

- `ml/split.py`

- `tests/test_features.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Opcional Glue/Athena para Gold features, só se custo aprovado.

2. salvar feature dataset em prefixo ML exclusivo.

3. estudar Feature Store.

## Testes e investigação (45 min)

1. Mudança em evento futuro não altera feature anterior.

2. testar limites de janelas, missing e split com gap.

3. nenhuma coluna futura no X.

4. datas ordenadas.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Feature dataset versionado, split cronológico e schema documentado, teste anti-leakage.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Por que random split pode vazar?

- O que é janela causal?

- Quais features exigem normalização?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_23.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
