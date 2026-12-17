# LAB 06 — Lambda e streaming com estado

**Tempo:** 4h. **Pré-requisito:** [LAB_05.md](LAB_05.md).

## Objetivo e teoria (45 min)

Investigar Lambda Kinesis, partial batch, Flink, event time, watermarks. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/lambda/latest/dg/services-kinesis-batchfailurereporting.html

- https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar handler que decodifica envelope Kinesis base64, valida schema, classifica inválido e retorna batchItemFailures por sequence quando falha transitória.

2. implementar janela por ativo e watermark local (60s janela, 120s atraso), dedup e alerta de exemplo.

3. estudar checkpoint Flink.

### Entregáveis de código/artefatos sugeridos

- `streaming/handler.py`

- `streaming/windows.py`

- `tests/test_stream_processing.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Lambda via event source mapping com ReportBatchItemFailures habilitado, retries/idade/concorrência limitados.

2. teste pequeno aprovado.

3. Flink só PoC com orçamento e stop ou local PyFlink compatível.

## Testes e investigação (45 min)

1. Injetar evento válido, inválido, duplicado, atrasado e erro transitório.

2. medir contagem por janela e conferir que retries não duplicam side effects.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Handler distingue inválido permanente de retry, janela reproduzível e alert candidate determinístico; decisão Lambda x Flink registrada.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Event time x processing time?

- O que é watermark?

- Como evitar duplicidade após retry?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_06.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
