# LAB 17 — NestJS, Socket.IO e Redis

**Tempo:** 4h. **Pré-requisito:** [LAB_16.md](LAB_16.md).

## Objetivo e teoria (45 min)

Investigar gateway, JWT, rooms, pub/sub, snapshot, reconnect. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.nestjs.com/websockets/gateways

- https://socket.io/docs/v4/redis-adapter/

- https://socket.io/docs/v4/using-multiple-nodes/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar apps/api NestJS com REST snapshot/history/alerts e Socket.IO gateway.

2. JWT curto e guard validando tenant.

3. workers consomem fila e emit deltas versionados, coalescing <=1 Hz/asset.

4. redis adapter opcional local entre 2 processos.

5. documentar sticky sessions se polling.

### Entregáveis de código/artefatos sugeridos

- `apps/api/`

- `tests/e2e/socket.spec.ts`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Executar NestJS local consumindo SQS quando aprovado, role mínima.

2. Redis gerenciado reservado dia21.

3. sem secret em frontend, validar rede privada/TLS.

## Testes e investigação (45 min)

1. Jest/supertest/socket.io-client: token inválido rejeitado, tenant A/B não cruzam, snapshot + update, desordem e reconnect recuperam versão, duplicatas ignoradas.

2. dois nós Redis opcional.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] API e socket reais funcionando local, teste e evidência de isolamento; contrato de eventos publicado.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Socket.IO x WebSocket puro?

- Redis adapter garante replay?

- Como recuperar gaps?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_17.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
