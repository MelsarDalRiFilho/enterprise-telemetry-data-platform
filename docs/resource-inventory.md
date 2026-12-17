# Inventário de recursos

| Data UTC | Conta mascarada | Região | Serviço | Nome/ARN | Stack | Owner | Dependência | Status | Custo previsto | Expiração |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | ••••8952 | Global (CLI us-east-2) | AWS Budgets | etdp-lab-budget | Sem stack | etdp-lab | E-mail autorizado | RETAINED | US$ 0 | 2027-01-01T00:00:00Z |

## LAB 01 — orçamento autorizado e verificado

- ARN mascarado `arn:aws:budgets::********8952:budget/etdp-lab-budget`.
  Tags verificadas conforme [modelo](../infra/lab01/budget.example.json).
- Dezembro de 2026 UTC, US$ 5 mensais sobre o custo visível à conta, sem filtro
  por projeto. Alertas por e-mail quando o gasto real ultrapassar US$ 2,50,
  US$ 4 ou US$ 5. Sem ações automáticas. [Preço do monitoramento](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/).
- Retenção autorizada até 01/01/2027 00:00 UTC. O fim da vigência e a tag
  ExpiresAt não comprovam exclusão. Conferir STS, nome, conta e tags, pedir
  confirmação explícita para remover somente este orçamento ou renovar a
  retenção e atualizar o inventário conforme [teardown](../TEARDOWN.md).

## Capacidade teórica

Eventos = dispositivos × Hz × segundos. Volume = eventos × 1.000 bytes
de payload sintético. Unidades decimais, sem envelope, repetição ou compressão.

| Cenário | Taxa total | Duração | Eventos | Payload |
|---|---:|---:|---:|---:|
| Alvo local | 100/s | 60 s | 6.000 | 6 MB |
| Limite cloud proposto, 5 dispositivos a 2 Hz | 10/s | 300 s | 3.000 | 3 MB |
| Referência, 10.000 dispositivos a 0,2 Hz | 2.000/s | 1 dia | 172.800.000 | 172,8 GB |

A referência produz 2 MB/s e 5,184 TB em 30 dias. Picos e concentração
por tenant/dispositivo podem limitar partições antes da média agregada.
Valores para planejamento. Nenhuma carga executada ou autorizada.
