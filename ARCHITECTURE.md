# Arquitetura de referência — Enterprise Telemetry Data Platform (ETDP)

## Fluxos e fronteiras
```mermaid
flowchart TD
  D[Simuladores Python / MQTT] --> I[IoT Core mTLS]
  I --> K[Kinesis Data Streams]
  K --> F[Data Firehose]
  F --> B[(S3 Bronze JSONL)]
  K --> L[Lambda / Flink opcional]
  L --> DB[(DynamoDB: snapshot)]
  L --> E[EventBridge: alert candidates]
  E --> Q[SQS + DLQ]
  E --> N[SNS lab]
  DB --> DS[DynamoDB Streams]
  DS --> U[Lambda -> SQS updates]
  U --> A[NestJS worker + API Socket.IO]
  Q --> A
  DB --> A
  A --> R[Redis adapter opcional]
  A --> W[Next.js / ECharts]
  ERP[ERP PostgreSQL / API / DMS CDC] --> B
  B --> G[Glue PySpark / DQ]
  G --> S[(S3 Silver Iceberg/Parquet)]
  S --> H[(S3 Gold)]
  H --> T[Athena]
  T --> BI[BI / dashboard histórico]
  H --> ML[Python ML / SageMaker AI]
  ML --> P[(Predictions)]
  P --> A
  T --> TOOL[API de consultas permitidas]
  TOOL --> AI[Bedrock / RAG opcional]
  CW[CloudWatch / CloudTrail / IAM / Lake Formation] -.-> I
  CW -.-> G
  CW -.-> A
```
Este diagrama inclui alternativas: núcleo com Lambda, Glue, Athena, DynamoDB, SQS, NestJS e Next.js; Flink, DMS, ECS, Redis gerenciado, SageMaker e Bedrock como POCs condicionais. SQS de alertas e de updates são filas distintas; consumidores concorrentes dividem trabalho dentro de uma fila, não replicam para todos. O worker emite via Redis adapter para as instâncias API quando escalado. Long polling em múltiplas instâncias requer afinidade; websocket-only é alternativa testada com atenção a proxies (reconexão com snapshot obrigatório). Redis Pub/Sub não é armazenamento durável.

## Decisões importantes
- Tópico MQTT `etdp/{tenant_id}/{device_id}/telemetry`; autorização por certificado e thing; extrair identidade desde tópico confiável; rejeitar divergências payload/tópico.
- Partition key Kinesis = tenant+device, balancear alta cardinalidade; ordem por shard/partição de ingestão não equivale a event_time. Entrega pode duplicar; eventos têm ID estável e sequência por boot. Replays não geram notificações duplicadas.
- IoT Rules escreve no Kinesis, Firehose lê o stream (não criar duplicação IoT->Firehose adicional); preservar JSON original e ingested_at, separador newline por transformação quando necessário, validar parsing real. Bronze é append-only; objetos inválidos e DLQ separados. Não particionar por device para evitar small files. Bronze por chegada UTC, Silver por evento UTC.
- DynamoDB snapshot por tenant+asset; conditional update por timestamp e desempate estável; evento atrasado chega ao histórico, não retrocede painel. Streams/queue desacoplam publicação. Alertas têm chave determinística e estados OPEN/ACK/RESOLVED; regras com histerese, cooldown e persistência própria. Tratar retry e possível duplicação nos clientes.
- Dashboard carrega REST snapshot e histórico, conecta Socket.IO com token, recebe deltas agregados (ex.: máx 1 Hz/ativo). Usar versão/sequence, resync ao reconnect; o cliente não decide tenant. Salas por tenant/frota autorizadas.
- Silver valida unidades, deduplica por (tenant,event_id), mantém quarentena e vínculo corporativo as-of. Gold fatos e dimensões, SCD2 para alterações históricas; joins nunca apenas asset_id sem tenant. Athena consulta Gold com partições e workgroup; não utilizar como banco de baixa latência.
- MVP usa Parquet local com DuckDB/PySpark; Iceberg em Glue/Athena engine 3 quando liberado. Uma estratégia de tabela principal por ambiente; evitar dois writers simultâneos. Testar MERGE com fonte deduplicada.
- ML usa janela histórica causal, divisão temporal, baseline, modelo versionado, scores e limiar; sem uso em decisão crítica real. Bedrock usa ferramentas read-only em allowlist, filtros tenant e limite de saída, evidência e abstinência; não permite SQL livre ou autoexecução.
- Segurança transversal: TLS, IAM por serviço, KMS conforme necessidade, CloudTrail, políticas de dados, auditoria, logs sem segredos.

## Alvos de laboratório (propostos, não SLA)
Local: 100 eventos/s por 60 s, perda zero no reconciliado; P95 evento->snapshot <2s e painel <=2s após snapshot sob carga controlada; pipeline batch fresco <15 min após entrada no cenário pequeno (Firehose buffers variam). Cloud: 10 eventos/s por 5 min, somente aprovado. Medir latência com relógios UTC sincronizados, não confundir duração do evento com processamento. Atrasos intencionais são classificados separadamente. RPO/RTO definidos no lab 28 via exercício, não garantidos.
## Armazenamento
`s3://<bucket-projeto>/bronze/telemetry/ingest_date=YYYY-MM-DD/hour=HH/`, `bronze/erp/`, `quarantine/`, `silver/`, `gold/`, `athena-results/`, `ml/`. Event time e partições de chegada não são intercambiáveis. Catalogar apenas prefixos válidos, resultados Athena fora das tabelas.
