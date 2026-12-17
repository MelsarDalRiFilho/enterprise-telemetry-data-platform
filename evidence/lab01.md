# LAB 01 — Evidência local de 16/12/2026 (São Paulo)

## Ambiente e regressão

| Comando | Exit code | Resultado |
|---|---:|---|
| `grep PRETTY_NAME /etc/os-release` | 0 | Ubuntu 22.04.5 LTS, alvo 24 pendente |
| `python3 --version`, `git --version`, `aws --version` | 0 cada | Python 3.10.12, Git 2.34.1, AWS CLI 2.43.3 |
| `node --version`, `docker --version`, `make --version`, `java -version` | 0 cada | Node v24.21.0, Docker 29.10.2, Make 4.3, OpenJDK 11.0.33.1 |
| `python3 -m venv .venv` | 0 | PASS, somente biblioteca padrão |
| `.venv/bin/python -m unittest discover -s tests -v` antes da correção | 1 | FAIL em test_counts com UTC Z, test_corporate passou |
| `make test` após normalizar Z para +00:00 | 0 | PASS, 9 testes |
| `bash -n scripts/preflight.sh` e `bash -n scripts/inspect_aws.sh` | 0 cada | PASS, sintaxe |
| `.venv/bin/python -` com json.loads sobre docs/iam/*.json | 0 | PASS, 2 documentos, somente sintaxe |
| `.venv/bin/python -` com cópia temporária de scripts/generate_fixtures.py e comparação read_bytes | 0 | PASS, expected.json, telemetry.jsonl, assets.csv e maintenance.csv idênticos |
| `git diff --check` | 0 | PASS |

Fixtures existentes, sem mudança em expected.json. Dos 243 registros, 240
válidos únicos (4 atrasados), 1 duplicado, 1 inválido por velocidade e 1
divergência de identidade. Quatro ativos e R$ 500,00 de manutenção sintética.

## Preflight simulado em tests/test_preflight.py

PATH isolado em diretório temporário. Perfil sintético, us-east-2 e conta
fictícia de 12 dígitos iniciada com zero. Códigos do script dentro da suíte.

| Entrada | Exit code esperado e observado | Resultado |
|---|---:|---|
| Perfil, região ou conta ausente | 2 | PASS, sem chamada |
| Perfil em branco, us-east-1 ou conta curta | 2 | PASS, sem chamada |
| CLI indisponível | 3 | PASS, sem chamada |
| AccessDenied simulado, CLI retorna 254 | 4 | PASS |
| Conta divergente ou resposta vazia | 5 | PASS |
| Conta igual | 0 | PASS |

Nos casos de chamada, verificados argumentos, chamada única e ausência de
identificadores e diagnósticos privados na saída. AccessDenied é uma falha
injetada da CLI, sem inferência sobre SCP real.

**CLOUD SKIP** — sem autorização para etapa AWS e região não confirmada.
Nenhuma consulta a perfis reais, STS, IAM, Billing ou serviços. Compatibilidade
com Ubuntu 24 e runtimes Spark/Glue não testada neste ambiente.

## Retomada da extensão AWS em 17/12/2026 às 01:59 UTC

- `make test` retornou 0 com 9 testes. `aws configure list-profiles` e
  `aws configure get region --profile mobility-lab` retornaram 0.
  Região local us-east-2. A listagem de configuração teve saída filtrada.
- `bash scripts/preflight.sh` com perfil, região e conta esperada explícitos
  retornou 4. Diagnóstico filtrado de `aws sts get-caller-identity` retornou
  255 por sessão expirada. Conta ainda não validada. Sem tentativa em outra região.
- Validação offline do exemplo de orçamento com conta e destinatário fictícios,
  exit code 0. A opção de geração de esqueleto é necessária para manter este
  comando local.

```bash
aws budgets create-budget --region us-east-2 --no-sign-request \
  --cli-input-json file://infra/lab01/budget.example.json --generate-cli-skeleton output
```

O exemplo cobre dezembro de 2026 UTC e monitora o custo total visível à conta.
O fim da janela de monitoramento não substitui a revisão de teardown.
A [tabela de endpoints](https://docs.aws.amazon.com/general/latest/gr/billing.html)
indica budgets.amazonaws.com. Confirmar permissão para o serviço global com
o administrador. Nenhuma alteração de região autorizada.

## Sessão autenticada em 17/12/2026 UTC

O operador confirmou a região us-east-2, o acesso ao AWS Budgets global
e a autorização para criar e manter o orçamento até o fim de dezembro UTC.
Perfil mobility-lab, conta mascarada ********8952. Comandos de leitura
precedidos de `bash scripts/preflight.sh` com região, perfil e conta explícitos.

| Comando | Exit code | Resultado |
|---|---:|---|
| `aws login --profile mobility-lab --region us-east-2` | 0 | PASS, login interativo |
| `aws configure list --profile mobility-lab --region us-east-2` | 0 | PASS, perfil e região conferidos |
| `bash scripts/preflight.sh` | 0 | PASS, STS real confirmou a conta |
| `aws budgets describe-budgets` com filtro pelo nome | 0 | null, inconclusivo |
| `aws budgets describe-budget` para etdp-lab-budget | 254 | NotFoundException esperado, nome livre às 02:02 UTC |
| `make test` | 0 | PASS, 9 testes locais |

## Orçamento real verificado em 17/12/2026, 02:03–02:05 UTC

Entrada conforme [modelo](../infra/lab01/budget.example.json), com conta
e e-mail autorizados substituídos em memória. Perfil mobility-lab, região
us-east-2 e preflight STS com exit code 0 antes de cada operação AWS.
Comandos abaixo resumidos para omitir identificadores e destinatário.

| Comando | Exit code | Resultado |
|---|---:|---|
| `make test` | 0 | 9 testes PASS |
| `aws budgets describe-budgets` | 0 | Nome livre antes de ambas as tentativas |
| `aws budgets create-budget --cli-input-json file:///dev/stdin` | 252 | FAIL local, CLI não leu JSON pelo pipe, reproduzido offline |
| `aws budgets create-budget --cli-input-json file:///proc/self/fd/<fd>` | 0 | PASS após validar offline com arquivo temporário anônimo |
| `aws budgets describe-budget` | 0 | COST, MONTHLY, USD 5, de 01/12/2026 até 01/01/2027 exclusivo, UTC |
| `aws budgets describe-notifications-for-budget` | 0 | Três ACTUAL, GREATER_THAN, estado OK. Comparação inicial inconclusiva por ausência de ThresholdType na resposta |
| `aws budgets describe-subscribers-for-notification` | 0 cada | Consultas pelos campos retornados e depois com PERCENTAGE explícito para 50, 80 e 100. Um destinatário correto por alerta |
| `aws budgets list-tags-for-resource` | 0 | As quatro tags conferem com o modelo |

Entrega de mensagens SKIP, sem induzir gastos. Sem consulta ao faturamento
consolidado. CDK synth/diff SKIP, CLI CDK ausente e orçamento criado diretamente
pela AWS CLI, sem aplicação CDK ou stack neste fluxo.
