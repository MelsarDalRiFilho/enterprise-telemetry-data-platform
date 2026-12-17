# LAB 07 — Checkpoint ingestão e resiliência

**Tempo:** 4h. **Pré-requisito:** [LAB_06.md](LAB_06.md).

## Objetivo e teoria (45 min)

Investigar carga, latência, throughput, reconcilição, quotas. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/streams/latest/dev/monitoring-with-cloudwatch.html

- https://aws.amazon.com/architecture/well-architected/

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Executar pipeline local completo com seed fixa e cenários normal, desconexão, consumidores lentos e duplicatas.

2. medir P50/P95/P99 com relógio sincronizado, taxa de erros, lag e raw count.

3. produzir runbook de diagnóstico, gráfico ou CSV.

4. desenhar custo escala 10k devices.

### Entregáveis de código/artefatos sugeridos

- `evidence/week1.md`

- `scripts/reconcile.py`

- `docs/runbook-ingestion.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Somente carga curta autorizada.

2. comparar CloudWatch Kinesis/Firehose e contagem S3 após buffer.

3. parar produtores e liberar computação ociosa.

## Testes e investigação (45 min)

1. Local 100/s por 60s se host suporta.

2. conferir generated=confirmed+spooled+dropped explicado.

3. simular restart e recuperar offsets.

4. medir pico sem extrapolar para AWS.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Evidência com percentis e denominadores, 0 perda inexplicada; gargalo e limites documentados; checkpoint W1.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Como provar ausência de perda?

- Por que percentis?

- Qual custo dominante em picos?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_07.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
