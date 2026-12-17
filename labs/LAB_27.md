# LAB 27 — Bedrock, RAG e ferramentas

**Tempo:** 4h. **Pré-requisito:** [LAB_26.md](LAB_26.md).

## Objetivo e teoria (45 min)

Investigar LLM retrieval, Converse, tool calling, guardrails, avaliação. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html

- https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar manual técnico fictício e índice lexical local (RAG simples), tool allowlist get_asset_summary/get_alerts/get_maintenance com tenant verificado, parâmetros validados, SQL template read-only e limites.

2. simulador LLM stub.

3. resposta com fontes, abstinência e sem comandos de manutenção autônomos.

### Entregáveis de código/artefatos sugeridos

- `ml/assistant.py`

- `fixtures/manual.md`

- `tests/test_assistant.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Validar modelo disponível na região autorizada e custo/tokens.

2. Boto3 bedrock-runtime Converse somente se aprovado, limitar turns/tool calls/tokens.

3. opcional embeddings/vector store só com orçamento. Não usar dados reais.

## Testes e investigação (45 min)

1. Testar referência correta, resposta sem fonte, tentativa de prompt injection no manual, ferramenta não permitida, tenant B, limite de tokens/requests e modelo indisponível.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Assistente recupera fatos autorizados, cita fontes e diz não saber; stub diferenciado de LLM real; checklist de avaliação.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- RAG x fine tuning?

- Como impedir tool injection?

- Por que SQL livre é risco?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_27.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
