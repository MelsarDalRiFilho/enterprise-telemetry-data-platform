# Teardown seguro (ao final de cada sessão AWS e evolução 28)

1. Parar simuladores e produtores, desativar regras IoT de laboratório e event source mappings; drenar ou registrar pendências e exportar evidências sintéticas. Interromper agendamentos Step Functions/EventBridge, jobs Glue, DMS e Flink; confirmar status real.
2. Antes de excluir: conferir aws sts get-caller-identity, perfil/região, inventory e tags; revisar CDK diff/CloudFormation, identificar dependências e retenções. Solicitar confirmação explícita dos IDs exatos, mostrar impacto. Nunca remover recurso compartilhado, conta, IAM de terceiros, chaves ou buckets não registrados.
3. Remover primeiro apps e compute: tasks/services ECS, listeners/ALB/target groups exclusivos, endpoints/transform/training SageMaker e recursos de notebook/Studio, Flink apps, DMS tasks/instances, RDS/Redshift/Redis dedicados, Grafana/BI lab e assinaturas próprias (verificar política de retenção/custo). Liberar NAT/EIP/ENI/volumes/snapshots apenas exclusivos.
4. Remover mapeamentos Lambda, funções, alarmes, regras EventBridge, subscriptions SNS, filas SQS/DLQ, DynamoDB e backups exclusivos, Firehose (aguardar flush e término), Kinesis. Desativar certificado IoT, detach policy/thing, excluir referências e certificados próprios; revogar/destruir chave local somente após decisão.
5. Remover crawlers/jobs/workflows/tabelas/catalog databases exclusivos, workgroups Athena, Lake Formation grants exclusivos. Deletar stacks por ordem inversa, revisando recursos Retain e falhas DELETE_FAILED. CDK destroy apenas stack explicitamente identificado, com confirmação, nunca --all/--force.
6. Buckets: inventariar objetos, versões e delete markers, multipart uploads, retenções/lock; confirmar descarte. Esvaziar somente bucket lab autorizado, incluindo versões e multipart; excluir bucket somente se exclusivo e vazio. Não usar rm --recursive genérico. KMS customer keys próprias: avaliar retenção de dados antes de qualquer scheduled deletion; não remover chave compartilhada.
7. Remover roles/policies exclusivos após consumidores; logs/CloudWatch dashboards/measures conforme inventário; manter evidências locais sanitizadas. Verificar Billing/Cost Explorer posteriormente (atraso). Conferir recursos por serviços, regiões autorizadas e global IAM; tags não listam tudo.
8. Registrar para cada ID DELETED/RETAINED/BLOCKED, motivo, data e custo recorrente. Não afirmar ausência de custos sem verificação. Se SCP bloquear remoção, contatar administrador com ID do recurso e erro sanitizado.

Comandos de inspeção (variáveis definidas e verificadas pelo operador):
```bash
aws --profile "$AWS_PROFILE" --region "$AWS_REGION" sts get-caller-identity
aws --profile "$AWS_PROFILE" --region "$AWS_REGION" cloudformation list-stacks
aws --profile "$AWS_PROFILE" --region "$AWS_REGION" resourcegroupstaggingapi get-resources --tag-filters Key=Project,Values=enterprise-telemetry-data-platform
```
O último comando é auxiliar, não inventário completo. Não contém exclusões automáticas.
