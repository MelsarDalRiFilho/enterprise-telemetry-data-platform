# ETDP — Roadmap 
| Evolução | Foco | Pré-requisito | Entrega principal |
|---|---|---|---|
| [01](labs/LAB_01.md) | Fundamentos, ambiente e governança | Ambiente | scripts/preflight.sh |
| [02](labs/LAB_02.md) | IoT Core, MQTT e identidade | Evolução 1 | simulators/publisher.py |
| [03](labs/LAB_03.md) | Python concorrência e simulador | Evolução 2 | simulators/loadgen.py |
| [04](labs/LAB_04.md) | Kinesis Data Streams | Evolução 3 | ingestion/stream.py |
| [05](labs/LAB_05.md) | Firehose e S3 Bronze | Evolução 4 | pipelines/bronze/writer.py |
| [06](labs/LAB_06.md) | Lambda e streaming com estado | Evolução 5 | streaming/handler.py |
| [07](labs/LAB_07.md) | Checkpoint ingestão e resiliência | Evolução 6 | evidence/week1.md |
| [08](labs/LAB_08.md) | Data Lake e Parquet | Evolução 7 | pipelines/silver/parquet_demo.py |
| [09](labs/LAB_09.md) | Glue Catalog e Athena | Evolução 8 | analytics/sql/bronze.sql |
| [10](labs/LAB_10.md) | PySpark ETL Bronze→Silver | Evolução 9 | pipelines/silver/job.py |
| [11](labs/LAB_11.md) | Iceberg e cargas incrementais | Evolução 10 | pipelines/silver/incremental.py |
| [12](labs/LAB_12.md) | ERP, APIs e CDC | Evolução 11 | integrations/erp.py |
| [13](labs/LAB_13.md) | SQL avançado e Gold | Evolução 12 | analytics/sql/gold.sql |
| [14](labs/LAB_14.md) | Qualidade, orquestração e governança | Evolução 13 | pipelines/orchestrate.py |
| [15](labs/LAB_15.md) | DynamoDB e estado operacional | Evolução 14 | streaming/state_store.py |
| [16](labs/LAB_16.md) | Alertas e mensageria | Evolução 15 | alerts/engine.py |
| [17](labs/LAB_17.md) | NestJS, Socket.IO e Redis | Evolução 16 | apps/api/ |
| [18](labs/LAB_18.md) | Next.js, ECharts e dashboard live | Evolução 17 | apps/web/ |
| [19](labs/LAB_19.md) | BI e analytics histórico | Evolução 18 | analytics/kpi.md |
| [20](labs/LAB_20.md) | Observabilidade ponta a ponta | Evolução 19 | observability/metrics.py |
| [21](labs/LAB_21.md) | Implantação, escalabilidade e segurança | Evolução 20 | infra/ecs_stack.py |
| [22](labs/LAB_22.md) | Python Data Science e EDA | Evolução 21 | ml/eda.ipynb |
| [23](labs/LAB_23.md) | Séries temporais e features | Evolução 22 | ml/features.py |
| [24](labs/LAB_24.md) | Detecção de anomalias | Evolução 23 | ml/anomaly.py |
| [25](labs/LAB_25.md) | Risco de falha e validação | Evolução 24 | ml/failure_model.py |
| [26](labs/LAB_26.md) | SageMaker AI e inferência | Evolução 25 | ml/train.py |
| [27](labs/LAB_27.md) | Bedrock, RAG e ferramentas | Evolução 26 | ml/assistant.py |
| [28](labs/LAB_28.md) | Integração final, DataOps e revisão | Evolução 27 | evidence/final.md |

## Checkpoints e decisões de escopo
- D7: ingestão e dois consumidores reproduzíveis; nenhuma perda inexplicada.
- D14: Silver/Gold consistentes, ERP as-of e qualidade; Parquet local é suficiente se Iceberg bloqueado.
- D21: dashboard real Socket.IO, reconexão, isolamento de tenants, operações e BI histórico.
- D28: alerta, ML e assistente integrados; relatório, recursos limpos e lacunas documentadas.
- P0: não sacrificar pipeline completo por serviço opcional. P1: POCs Flink, Iceberg, DMS, Lake Formation, ECS, SageMaker, Bedrock quando aprovadas. P2: alternativas MSK, EMR, MWAA, Redshift, Grafana, Greengrass, Location Service, OpenSearch, Timestream for InfluxDB, AppFlow; revisar conceitos e decisões, não provisionar tudo.
