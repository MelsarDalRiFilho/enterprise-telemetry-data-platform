# LAB 26 — SageMaker AI e inferência

**Tempo:** 4h. **Pré-requisito:** [LAB_25.md](LAB_25.md).

## Objetivo e teoria (45 min)

Investigar training jobs, batch transform, MLOps, registry, monitoring. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html

- https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Empacotar pipeline treinado com dependências fixas, script train/predict e FastAPI local.

2. gerar predictions schema com model_version e window_end.

3. simular pipeline batch com idempotência e healthcheck.

4. comparar endpoint real-time vs batch/serverless.

### Entregáveis de código/artefatos sugeridos

- `ml/train.py`

- `ml/predict.py`

- `ml/service.py`

- `tests/test_inference.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Confirmar região/quotas, imagem suportada e role mínima.

2. job Training ou Batch Transform curto via SageMaker SDK (input/model/output S3 lab), revisar instance type/custo.

3. manter endpoints desligados ou remover imediatamente. Validar resultado real ou marcar SKIP.

## Testes e investigação (45 min)

1. Fixture entrada, schema saída, versão estável, erro de feature ausente, comparação score local vs cloud se feito.

2. teste predict idempotente.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Predictions consumíveis por API/dashboard; model card, reprodutibilidade e inventário sem endpoint órfão.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Batch x endpoint?

- Como detectar model drift?

- Por que versionar features junto ao modelo?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_26.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
