# Progresso — preencha durante os labs
Estados: TODO, LOCAL PASS, CLOUD PASS, CLOUD SKIP, BLOCKED, FAIL. Não marque PASS sem teste.
| Evolução | Local | Cloud | Evidência / commit | Tempo | Recursos retidos / custo |
|---|---|---|---|---|---|
| 01 | LOCAL PASS | CLOUD PASS | [Evidência](evidence/lab01.md) | ~7 min de execução assistida acumulada | etdp-lab-budget até 01/01/2027 00:00 UTC, US$ 0 estimado |
| 02 | TODO | TODO | | | |
| 03 | TODO | TODO | | | |
| 04 | TODO | TODO | | | |
| 05 | TODO | TODO | | | |
| 06 | TODO | TODO | | | |
| 07 | TODO | TODO | | | |
| 08 | TODO | TODO | | | |
| 09 | TODO | TODO | | | |
| 10 | TODO | TODO | | | |
| 11 | TODO | TODO | | | |
| 12 | TODO | TODO | | | |
| 13 | TODO | TODO | | | |
| 14 | TODO | TODO | | | |
| 15 | TODO | TODO | | | |
| 16 | TODO | TODO | | | |
| 17 | TODO | TODO | | | |
| 18 | TODO | TODO | | | |
| 19 | TODO | TODO | | | |
| 20 | TODO | TODO | | | |
| 21 | TODO | TODO | | | |
| 22 | TODO | TODO | | | |
| 23 | TODO | TODO | | | |
| 24 | TODO | TODO | | | |
| 25 | TODO | TODO | | | |
| 26 | TODO | TODO | | | |
| 27 | TODO | TODO | | | |
| 28 | TODO | TODO | | | |

## Diário
- Data, lab, plano, comandos, testes, resultados, interpretação, custo e teardown.

### 16/12/2026 — LAB 01 — Fundamentos, ambiente e governança

- Sessão assistida de aproximadamente 2 min (01:48–01:51 UTC de 17/12,
  tempo arredondado). Roteiro didático de 4 h. Estado inicial TODO, inventário
  vazio. Preservadas as alterações preexistentes em .gitignore e .env.example.
- Ambiente e comandos em [evidence/lab01.md](evidence/lab01.md).
  `python3 -m venv .venv`, regressão com `.venv/bin/python -m unittest discover -s tests -v`,
  correção UTC em tests/test_fixtures.py e `make test` pelo Makefile.
  Ubuntu 22.04.5 com Python 3.10 exigiu converter Z em +00:00 na leitura.
  Revalidar no Ubuntu 24 quando disponível.
- scripts/preflight.sh e entrada compatível scripts/inspect_aws.sh.
  PASS em 2 testes de fixtures e 7 com CLI simulada em tests/test_preflight.py.
  STS verifica a conta. A role efetiva e a autorização regional exigem revisão própria.
- [ADR 001](docs/adr/001-region.md), docs/iam/iot-trust.json e
  docs/iam/kinesis-write.json separam confiança e permissão de escrita.
  Apenas validação sintática dos JSONs. [Inventário, capacidade e orçamento](docs/resource-inventory.md).
- CLOUD SKIP. Aguardar confirmação administrativa de us-east-2, conta, perfil
  e restrições, seguida de autorização explícita para a extensão. Custo AWS
  incremental estimado em US$ 0, faturamento não consultado. Nenhum recurso
  criado ou retido pela sessão, nenhum teardown aplicável. Estado de recursos
  anteriores desconhecido. Aguardar orientação antes de avançar.

### 16/12/2026 — LAB 01 — Retomada do acesso AWS

- Cerca de 2 min. Regressão local PASS (9 testes). Perfil mobility-lab
  configurado em us-east-2. CLOUD BLOCKED por sessão expirada no STS.
  Comandos e resultados em [evidência](evidence/lab01.md).
- [Exemplo de orçamento](infra/lab01/budget.example.json) validado offline.
  Nenhuma criação ou remoção. Custo incremental previsto US$ 0, sem consulta
  ao faturamento. Pendente login interativo, confirmação da região e acesso
  ao Budgets, destinatário autorizado e aprovação da janela de retenção.

### 16/12/2026 — LAB 01 — Acesso restabelecido

- Em ~1 min, login interativo, configuração local, STS e leitura de Budgets
  verificados na conta final 8952, perfil mobility-lab e região us-east-2.
  Confirmação administrativa informada pelo operador. [Evidência](evidence/lab01.md).
- Orçamento autorizado até 01/01/2027 00:00 UTC, nome disponível. Aguardando
  e-mail para os três alertas. Nenhum recurso criado nesta verificação.
  Custo incremental previsto US$ 0, sem faturamento consultado.

### 16/12/2026 — LAB 01 — Orçamento implantado

- ~2 min adicionais. CLOUD PASS para STS e orçamento. Regressão local PASS.
  [Evidência](evidence/lab01.md) com comandos, correção do pipe da CLI e
  validações de valor, vigência, notificações, destinatário e tags.
- [Inventário](docs/resource-inventory.md) atualizado. Apenas etdp-lab-budget
  retido até 01/01/2027 00:00 UTC. Rever e solicitar confirmação antes de
  remover. Monitoramento estimado em US$ 0. Gasto da conta não apurado.
  Alertas podem atrasar e não bloqueiam consumo. Entrega de e-mail não testada.
  Sem stack CDK, sem alteração IAM e sem execução do LAB 02.
