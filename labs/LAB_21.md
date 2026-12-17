# LAB 21 — Implantação, escalabilidade e segurança

**Tempo:** 4h. **Pré-requisito:** [LAB_20.md](LAB_20.md).

## Objetivo e teoria (45 min)

Investigar Docker, ECS Fargate, ALB, ElastiCache, CI/CD. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html

- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Criar Dockerfiles multi-stage e compose local API/UI/Redis, healthcheck e env.

2. dois gateways com adapter e teste de reconexão.

3. pipeline CI lint/tests/build sem deploy automático.

4. calcular task count e conexão por nó.

5. threat model e ADR deploy.

### Entregáveis de código/artefatos sugeridos

- `infra/ecs_stack.py`

- `compose.yaml`

- `.github/workflows/ci.yml`

- `evidence/week3.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. CDK synth/diff ECS/ALB/Redis privado.

2. deploy opcional curto aprovado, verificar TLS/IAM task role, security groups e sticky sessions se polling.

3. remover recursos com cobrança recorrente.

## Testes e investigação (45 min)

1. docker compose up --build local, health checks e testes e2e.

2. derrubar uma instância e reconectar.

3. simular Redis indisponível.

4. scan secrets e revisar imagens.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Demo W3 reproduzível por compose, isolamento tenant, reconexão e deploy/teardown documentados; nenhum serviço caro esquecido.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Task role x execution role?

- ALB e sticky sessions?

- Qual ponto único de falha?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_21.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
