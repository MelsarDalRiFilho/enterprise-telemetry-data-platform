# Mapa de serviços e decisões

P0=prática essencial (local e AWS quando autorizado); P1=POC curta; P2=revisão comparativa. Não é requisito provisionar todos.

| Serviço | P | Responsabilidade | Escolha / alternativa | Evolução |
|---|---|---|---|---|
| IAM/STS/SCP | 0 | Identidade, roles, guardrails | SCP delimita permissões; não concede acesso | 1 |
| KMS/Secrets Manager | 1 | Criptografia e segredos | Managed keys quando adequadas; sem segredo no Git | 1 |
| VPC/Endpoints | 1 | Rede privada | Evitar NAT ocioso; comparar endpoints/preços | 1,21 |
| CLI/SDK/CDK | 0 | Automação e IaC | CLI inspeção; Boto3 código; CDK deploy revisado | 1 |
| AWS IoT Core | 0 | MQTT mTLS e regras | Não autenticamos dispositivos no Kinesis direto | 2 |
| IoT Device Management/Defender/Greengrass | 2 | Gestão, auditoria de dispositivos e edge | Spool local; gestão de frota em escala | 2 |
| Kinesis Streams | 0 | Log streaming com consumidores e replay | MSK para Kafka/ecossistema; SQS para fila | 4 |
| Amazon Data Firehose | 0 | Entrega batelada e transformação | Lambda consumer custom quando necessário | 5 |
| S3 | 0 | Lake e artefatos | Versionamento/lifecycle conforme necessidade | 5,8 |
| Lambda | 0 | Processamento event-driven e curto | Flink para streaming com estado/janelas | 6 |
| Managed Service for Apache Flink | 1 | Estado, event time, CEP | Local PyFlink ou janela Python didática | 6 |
| Glue Catalog | 0 | Metadados e schemas | DDL explícito vs crawler | 9 |
| Athena | 0 | SQL serverless no lake | DuckDB local; Redshift para workload warehouse | 9,13 |
| Glue ETL, Data Quality | 0 | Spark batch, DQ | EMR para controle de cluster, Databricks para lakehouse | 10,14 |
| Apache Iceberg | 1 | Formato de tabela no S3 | Parquet não fornece ACID sozinho | 11 |
| DMS, RDS/Aurora | 1 | CDC e sistema relacional | PostgreSQL/SQLite sintético, API batch | 12 |
| AppFlow/DataSync | 2 | SaaS/files integration | APIs ou transferência controlada | 12 |
| Step Functions | 1 | Orquestração e estados | MWAA para DAGs complexos; Glue workflow simples | 14 |
| Lake Formation | 1 | Governança do catálogo | IAM necessário; testar grants e data filters | 14 |
| DataZone/Macie | 2 | Descoberta, governança e dados sensíveis | Catálogo e política organizacional | 14 |
| DynamoDB | 0 | Snapshot por chave, Streams | RDS para integridade relacional; timeseries store para histórico operacional | 15 |
| SNS/SQS/EventBridge | 0 | Notificação/fila/roteamento | SNS fan-out, SQS trabalho, EventBridge eventos | 16 |
| API Gateway/AppSync | 2 | APIs e realtime alternativos | NestJS Socket.IO usa servidor próprio | 17 |
| ECS Fargate/ALB | 1 | Contêineres de longa duração | EC2/EKS para controle extra; local Docker | 21 |
| ElastiCache | 1 | Redis/Valkey adapter | Redis local; não durável para replay | 17,21 |
| QuickSight / Quick Suite | 1 | BI | Power BI ou dashboard custom | 19 |
| Redshift | 2 | Warehouse | Athena em consulta ad hoc lake | 19 |
| Managed Grafana/Prometheus | 2 | Ops | CloudWatch, Grafana local e OTel | 20 |
| Location Service | 2 | Mapas e geofencing | MapLibre local + dados sintéticos; licenças/termos | 18 |
| OpenSearch/Timestream for InfluxDB | 2 | Pesquisa/analytics operacional, séries temporais | DynamoDB estado + S3 histórico; confirmar oferta regional | 15,19 |
| CloudWatch/CloudTrail/Config | 0/2 | Métricas/logs, auditoria, configuração | OTel/X-Ray para traces | 20 |
| SageMaker AI | 1 | Treino/inferência ML gerenciada | sklearn local + FastAPI/batch | 26 |
| Bedrock | 1 | LLM via APIs, retrieval | stub local; limites e modelos regionais | 27 |
| Budgets/Cost Explorer | 0 | FinOps | alertas não garantem bloqueio de consumo | 1,28 |

## Perguntas arquiteturais por serviço
Propósito, interface, IAM, quotas e capacidade, modelo de entrega e ordenação, tempo/estado/replay, falhas, SLO, métricas, unidade de cobrança, dependências, alternativa, operação/remoção. Consulte o guia oficial e preços antes de usar.
## Referências gratuitas
- https://skillbuilder.aws/ (parte gratuita; alguns labs exigem pagamento)
- https://workshops.aws/
- https://aws.amazon.com/architecture/
- https://aws.amazon.com/blogs/big-data/
- https://aws.amazon.com/blogs/iot/
- https://github.com/aws-samples
- https://docs.aws.amazon.com/
- https://aws.amazon.com/pricing/
- https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html
