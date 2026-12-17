# LAB 01 — Fundamentos, ambiente e governança

**Tempo:** 4h. **Pré-requisito:** [README](../README.md).

## Objetivo e teoria (45 min)

Investigar AWS CLI, IAM, STS, SCP, VPC, KMS, CDK, Budgets. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html

- https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html

- https://docs.aws.amazon.com/cdk/v2/guide/home.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Verificar Ubuntu, python3, git, aws --version e Node.

2. criar venv, configurações, Makefile e inventário.

3. implementar script preflight que exige perfil/região explícitos e valida identidade sem imprimir credenciais.

4. desenhar trust policy e mínimo privilégio para IoT→Kinesis.

5. calcular capacidade e abrir ADR de região.

### Entregáveis de código/artefatos sugeridos

- `scripts/preflight.sh`

- `Makefile`

- `docs/adr/001-region.md`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Executar aws configure list-profiles, aws configure list --profile "$AWS_PROFILE" e aws sts get-caller-identity com região explícita.

2. confirmar home region e permissões com administrador.

3. só após aprovação criar orçamento ou stack vazio com tags, executar cdk synth/diff.

## Testes e investigação (45 min)

1. Testar ausência de perfil/região, configuração errada, simular AccessDenied.

2. comparar conta esperada.

3. rodar testes das fixtures.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Preflight falha fechado; região confirmada ou AWS bloqueada anotada; inventário e orçamento proposto; fixtures passam.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- O que diferencia role, policy e SCP?

- Por que budget não é hard cap?

- Como isolar ambientes?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_01.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
