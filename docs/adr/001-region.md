# ADR 001 — Região e isolamento do LAB 01

**Decisão de 16/12/2026** — execução local. Região AWS pendente de confirmação.

Há indicação histórica de restrição regional. O preflight aceita apenas a candidata
`us-east-2`, perfil explícito e conta esperada de 12 dígitos. O operador deve
obter os três valores de fonte autorizada. A lista local reduz o risco de erro
de digitação, mas exige revisar este ADR, script e testes se a região mudar.
Descartamos usar a região padrão do perfil ou tentar outra região após uma
negação. Ambas as opções dificultam auditar o destino.

Antes de qualquer operação, confirmar com o administrador conta, região,
SCPs, serviços, cotas e preços. Preferir conta de laboratório separada,
perfil temporário por ambiente e roles dedicadas. Prefixos e tags ajudam
na identificação e no teardown. O isolamento depende das políticas de acesso.

## Do terminal até o stream

- A [CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)
  seleciona a sessão. Executar o preflight antes de cada operação cloud autorizada,
  fora do fluxo de eventos. Uma sessão expirada interrompe o processo.
  [GetCallerIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html)
  identifica o chamador mesmo com negação explícita dessa ação. Comparamos apenas
  a conta. Uma role errada na mesma conta pode passar.
- [IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
  permite reutilizar uma role por integração. A [SCP](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)
  restringe permissões em contas membro. Uma negação aplicável pode impedir a escrita
  mesmo com a role correta. Interromper e registrar a falha sem expor identificadores.
- Para a role proposta `etdp-lab-iot-kinesis`, a [confiança](../iam/iot-trust.json)
  exige serviço, conta e regra exatos para evitar uso por outra origem.
  A [permissão](../iam/kinesis-write.json) concede uma operação em um stream,
  sem leitura ou administração. Conta fictícia em ambos os documentos.
  Substituir e revisar em conjunto antes de qualquer uso. A identidade do tenant
  depende da autenticação MQTT e do tópico autorizado. A role do serviço não a verifica.
  Ver [confiança do IoT](https://docs.aws.amazon.com/iot/latest/developerguide/iot-create-role.html)
  e [ação Kinesis](https://docs.aws.amazon.com/iot/latest/developerguide/kinesis-rule-action.html).
- VPC delimita redes das aplicações. Planejar endereços por zona e rotas antes
  de escalar. Sub-redes esgotadas impedem expansão. A integração gerenciada
  IoT → Kinesis dispensa criar uma rede própria neste exercício. Um
  [NAT gateway](https://aws.amazon.com/vpc/pricing/) pode cobrar por hora e volume.
- KMS controla chaves de criptografia. Uma chave gerenciada pelo cliente traz
  controle adicional e exige revisar a política de chave e as permissões do produtor.
  Negação ou limite de requisições pode interromper gravações. Estimar
  [chaves e chamadas](https://aws.amazon.com/kms/pricing/) antes de optar por ela.
- [CDK](https://docs.aws.amazon.com/cdk/v2/guide/home.html) gera templates CloudFormation
  reutilizáveis. Preferimos stacks por etapa ao trabalho manual no console para
  limitar o impacto de falhas. Revisar synth, diff, permissões e custo dos recursos
  antes do deploy. Nenhum stack neste laboratório.
- [Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
  acompanha o gasto agregado com atraso. Limitar o volume na origem também evita
  que picos de ingestão consumam o orçamento antes do alerta.

## Atualização em 16/12/2026 (São Paulo)

O operador confirmou com o administrador o uso de us-east-2 e do Budgets
global para o LAB 01. Mantemos us-east-2 explícita na CLI. A sessão do perfil
mobility-lab foi validada pelo STS e a consulta ao Budgets chegou ao serviço.
O escopo da aprovação limita-se ao orçamento documentado no inventário.
