# LAB 28 — Integração final, DataOps e revisão

**Tempo:** 4h. **Pré-requisito:** [LAB_27.md](LAB_27.md).

## Objetivo e teoria (45 min)

Investigar arquitetura, FinOps, RPO/RTO, segurança, portfólio. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://aws.amazon.com/architecture/well-architected/

- https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Rodar fluxo local do sensor até Bronze/Silver/Gold, ERP, estado, alertas, Socket.IO, BI, ML e assistente.

2. testar falha, restart/replay e atraso.

3. compilar ADRs, diagramas, checklist de segurança, SLO e capacidade.

4. apresentar demo de 10 min e registrar pontos de melhoria.

### Entregáveis de código/artefatos sugeridos

- `evidence/final.md`

- `docs/adr/`

- `docs/runbook.md`

- `PROGRESS.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Checar somente recursos autorizados, executar smoke test curto onde disponível.

2. aplicar TEARDOWN.md com inventário confirmado. Revisar Cost Explorer após atraso, documentar SCP e validação ausente.

## Testes e investigação (45 min)

1. Reexecutar testes, reconciliação e smoke e2e.

2. medir recuperação real, freshness e P95.

3. confirmar isolamento tenants e que nenhum recurso ativo não intencional permanece.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Relatório final com evidências, comandos de reprodução, status por serviço, custos estimados/reais quando disponíveis e limitações; demo local end-to-end.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Qual trade-off principal?

- Onde há risco de perda/duplicação?

- Como demonstrar custo e reparabilidade?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_28.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
