# LAB 15 — DynamoDB e estado operacional

**Tempo:** 4h. **Pré-requisito:** [LAB_14.md](LAB_14.md).

## Objetivo e teoria (45 min)

Investigar PK/SK, GSI, conditional write, TTL, Streams. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html

- https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar state store local SQLite ou DynamoDB Local.

2. upsert condicional com event_time+event_id e version crescente, acesso por tenant+asset.

3. gerar outbox atômico local (não dual write desprotegido).

4. revisar modelo para hot tenant e TTL só onde expiração faz sentido.

### Entregáveis de código/artefatos sugeridos

- `streaming/state_store.py`

- `tests/test_state.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar DynamoDB on-demand aprovado, PK/SK e Streams NEW_IMAGE.

2. aplicar Put/UpdateItem condicional e consumir stream via Lambda test.

3. comparar DDB Local.

## Testes e investigação (45 min)

1. Enviar eventos t1,t3,t2,duplicado t3.

2. snapshot continua t3, versão muda apenas em atualização aceita.

3. tenant isolado.

4. replay seguro.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Snapshot monotônico, outbox/stream confirmado; medir read/write e discutir consistência.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Por que sort key?

- TTL é imediato?

- Como evitar regressão por atraso?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_15.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
