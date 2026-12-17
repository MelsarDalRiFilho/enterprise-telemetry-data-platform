# LAB 18 — Next.js, ECharts e dashboard live

**Tempo:** 4h. **Pré-requisito:** [LAB_17.md](LAB_17.md).

## Objetivo e teoria (45 min)

Investigar React, sockets, charts, UX, backpressure, mapas opcionais. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://nextjs.org/docs

- https://echarts.apache.org/handbook/en/

- https://socket.io/docs/v4/client-api/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar apps/web Next.js com shadcn/ui/Tailwind, painel conectividade, throughput, P95, alertas e séries por ativo.

2. carregar REST, aplicar updates versionados, buffer visual limitado, estados connecting/stale/error, reconectar com resync.

3. ECharts time series, mapa opcional com dados sintéticos.

### Entregáveis de código/artefatos sugeridos

- `apps/web/`

- `tests/e2e/dashboard.spec.ts`

- `evidence/dashboard.png`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Sem deploy obrigatório.

2. conectar API local à fila autorizada se existir.

3. definir CORS restrito e HTTPS no deploy.

## Testes e investigação (45 min)

1. Testar Playwright com fixture e simulador em execução: cartão muda após mensagem, alert ACK/resolve, reconnect, mobile, sem vazamento tenant, buffer máximo.

2. capturar screenshot e medir delay.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Dashboard funcional real via Socket.IO (não só mock estático); fontes e estados claros; histórico inicial e updates separados.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Por que não enviar todo stream à UI?

- Como virtualizar?

- O que significa stale?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_18.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
