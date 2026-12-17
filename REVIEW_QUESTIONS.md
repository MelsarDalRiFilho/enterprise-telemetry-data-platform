# Questões de revisão (84) e avaliação

Responda sem consultar solução primeiro. Escala: 0 não explica, 1 conceito, 2 explica com trade-off/evidência do projeto. Meta proposta: >= 80% no núcleo; repetir questões com nota <2. Compare com a pista e com o resultado observado, não decore definições.

## Evolução 01 — Fundamentos, ambiente e governança

- O que diferencia role, policy e SCP?

- Por que budget não é hard cap?

- Como isolar ambientes?

**Desafio de explicação:** descreva como verificou preflight falha fechado; região confirmada ou AWS bloqueada anotada; inventário e orçamento proposto; fixtures passam. Compare com [LAB 01](labs/LAB_01.md).

## Evolução 02 — IoT Core, MQTT e identidade

- QoS1 significa exatamente uma vez?

- Como revogar um dispositivo?

- Por que diferenciar thing e certificado?

**Desafio de explicação:** descreva como verificou 10 eventos recebidos, IDs preservados; identidade inválida não entra no fluxo confiável; prova local e TLS cloud separados. Compare com [LAB 02](labs/LAB_02.md).

## Evolução 03 — Python concorrência e simulador

- Quando asyncio ajuda?

- O que é backpressure?

- Como dimensionar spool offline?

**Desafio de explicação:** descreva como verificou relatório de reconciliação sem perdas não explicadas; CLI rejeita carga cloud acima do teto. Compare com [LAB 03](labs/LAB_03.md).

## Evolução 04 — Kinesis Data Streams

- SQS x Kinesis?

- Como hot shard surge?

- O que ordering por shard não garante?

**Desafio de explicação:** descreva como verificou dois consumidores independentes e replay demonstrado; diagrama/capacidade; sem throttle infinito. Compare com [LAB 04](labs/LAB_04.md).

## Evolução 05 — Firehose e S3 Bronze

- Por que Firehose não substitui Kinesis?

- Como buffer afeta latência?

- Por que evitar partição por device?

**Desafio de explicação:** descreva como verificou bronze preserva 100% eventos confirmados no teste e contabiliza duplicados; erro de entrega demonstrado em mock; sem bucket público. Compare com [LAB 05](labs/LAB_05.md).

## Evolução 06 — Lambda e streaming com estado

- Event time x processing time?

- O que é watermark?

- Como evitar duplicidade após retry?

**Desafio de explicação:** descreva como verificou handler distingue inválido permanente de retry, janela reproduzível e alert candidate determinístico; decisão Lambda x Flink registrada. Compare com [LAB 06](labs/LAB_06.md).

## Evolução 07 — Checkpoint ingestão e resiliência

- Como provar ausência de perda?

- Por que percentis?

- Qual custo dominante em picos?

**Desafio de explicação:** descreva como verificou evidência com percentis e denominadores, 0 perda inexplicada; gargalo e limites documentados; checkpoint W1. Compare com [LAB 07](labs/LAB_07.md).

## Evolução 08 — Data Lake e Parquet

- Formato de arquivo x formato de tabela?

- Por que reduzir small files?

- Como particionar?

**Desafio de explicação:** descreva como verificou bronze intacto; Parquet legível e resultados equivalentes; relatório comparativo com tamanho real. Compare com [LAB 08](labs/LAB_08.md).

## Evolução 09 — Glue Catalog e Athena

- Glue Catalog x S3?

- Quando crawler é inadequado?

- LIMIT reduz bytes sempre?

**Desafio de explicação:** descreva como verificou consultas reproduzíveis com partições, nenhuma saída Athena misturada ao lake; contagem consistente. Compare com [LAB 09](labs/LAB_09.md).

## Evolução 10 — PySpark ETL Bronze→Silver

- Shuffle x narrow transformation?

- Como tratar skew?

- Por que não inferir schema em produção?

**Desafio de explicação:** descreva como verificou silver único por evento e sem invalid; logs de qualidade por execução; plano Spark explicado. Compare com [LAB 10](labs/LAB_10.md).

## Evolução 11 — Iceberg e cargas incrementais

- O que Iceberg adiciona ao Parquet?

- Como lidar com concorrência?

- Bookmark elimina necessidade de idempotência?

**Desafio de explicação:** descreva como verificou merge idempotente no local; prova ACID real apenas se Iceberg executado; ADR Parquet vs Iceberg. Compare com [LAB 11](labs/LAB_11.md).

## Evolução 12 — ERP, APIs e CDC

- CDC x snapshot?

- Como preservar deletes?

- Por que join as-of?

**Desafio de explicação:** descreva como verificou integração corporativa reproducível e joins sem vazamento; órfãos contabilizados; CDC mock explicitamente rotulado. Compare com [LAB 12](labs/LAB_12.md).

## Evolução 13 — SQL avançado e Gold

- Por que não somar fact_telemetry com fact_maintenance direto?

- LAG x SUM OVER?

- Como otimizar Athena?

**Desafio de explicação:** descreva como verificou sQL entregue com expected results, grain e unidades; reset/gap explicitados; Gold reconciliado à Silver. Compare com [LAB 13](labs/LAB_13.md).

## Evolução 14 — Qualidade, orquestração e governança

- Qualidade de dado x observabilidade?

- IAM x Lake Formation?

- Quando usar MWAA?

**Desafio de explicação:** descreva como verificou runbook, DQ e relatório W2 completos; lineage simples e contagem de quarentena; AWS status declarado. Compare com [LAB 14](labs/LAB_14.md).

## Evolução 15 — DynamoDB e estado operacional

- Por que sort key?

- TTL é imediato?

- Como evitar regressão por atraso?

**Desafio de explicação:** descreva como verificou snapshot monotônico, outbox/stream confirmado; medir read/write e discutir consistência. Compare com [LAB 15](labs/LAB_15.md).

## Evolução 16 — Alertas e mensageria

- SQS x SNS x EventBridge?

- Por que visibility timeout?

- Como evitar tempestade de alertas?

**Desafio de explicação:** descreva como verificou alertas únicos com audit trail, consumidor tolera duplicação e falhas; política DLQ documentada. Compare com [LAB 16](labs/LAB_16.md).

## Evolução 17 — NestJS, Socket.IO e Redis

- Socket.IO x WebSocket puro?

- Redis adapter garante replay?

- Como recuperar gaps?

**Desafio de explicação:** descreva como verificou aPI e socket reais funcionando local, teste e evidência de isolamento; contrato de eventos publicado. Compare com [LAB 17](labs/LAB_17.md).

## Evolução 18 — Next.js, ECharts e dashboard live

- Por que não enviar todo stream à UI?

- Como virtualizar?

- O que significa stale?

**Desafio de explicação:** descreva como verificou dashboard funcional real via Socket.IO (não só mock estático); fontes e estados claros; histórico inicial e updates separados. Compare com [LAB 18](labs/LAB_18.md).

## Evolução 19 — BI e analytics histórico

- OLAP x OLTP?

- Quando usar Redshift?

- Freshness x accuracy?

**Desafio de explicação:** descreva como verificou painel histórico consistente com Gold, dicionário KPI e decisão BI, evidência de consulta. Compare com [LAB 19](labs/LAB_19.md).

## Evolução 20 — Observabilidade ponta a ponta

- SLI/SLO/SLA?

- CloudWatch x CloudTrail?

- Quais tags causam cardinalidade alta?

**Desafio de explicação:** descreva como verificou dashboard de ops, alerta de falha comprovado, runbook e métrica calculada com denominador; não confundir alarme infra com alerta de negócio. Compare com [LAB 20](labs/LAB_20.md).

## Evolução 21 — Implantação, escalabilidade e segurança

- Task role x execution role?

- ALB e sticky sessions?

- Qual ponto único de falha?

**Desafio de explicação:** descreva como verificou demo W3 reproduzível por compose, isolamento tenant, reconexão e deploy/teardown documentados; nenhum serviço caro esquecido. Compare com [LAB 21](labs/LAB_21.md).

## Evolução 22 — Python Data Science e EDA

- Correlação é causalidade?

- Quando usar mediana?

- Por que segmentar por carga?

**Desafio de explicação:** descreva como verificou relatório EDA com 3 gráficos, hipóteses/limitações e qualidade; nenhum dado sensível. Compare com [LAB 22](labs/LAB_22.md).

## Evolução 23 — Séries temporais e features

- Por que random split pode vazar?

- O que é janela causal?

- Quais features exigem normalização?

**Desafio de explicação:** descreva como verificou feature dataset versionado, split cronológico e schema documentado, teste anti-leakage. Compare com [LAB 23](labs/LAB_23.md).

## Evolução 24 — Detecção de anomalias

- Score é probabilidade?

- Como threshold influencia falsos positivos?

- Por que treinar com normal?

**Desafio de explicação:** descreva como verificou relatório com confusion matrix, scores e limiar, versionamento; distinguir anomalia de qualidade inválida. Compare com [LAB 24](labs/LAB_24.md).

## Evolução 25 — Risco de falha e validação

- PR-AUC x ROC-AUC em classe rara?

- Drift?

- Por que não usar custo futuro?

**Desafio de explicação:** descreva como verificou modelo experimental e relatório honestos, sem prometer predição real ou decisão de segurança. Compare com [LAB 25](labs/LAB_25.md).

## Evolução 26 — SageMaker AI e inferência

- Batch x endpoint?

- Como detectar model drift?

- Por que versionar features junto ao modelo?

**Desafio de explicação:** descreva como verificou predictions consumíveis por API/dashboard; model card, reprodutibilidade e inventário sem endpoint órfão. Compare com [LAB 26](labs/LAB_26.md).

## Evolução 27 — Bedrock, RAG e ferramentas

- RAG x fine tuning?

- Como impedir tool injection?

- Por que SQL livre é risco?

**Desafio de explicação:** descreva como verificou assistente recupera fatos autorizados, cita fontes e diz não saber; stub diferenciado de LLM real; checklist de avaliação. Compare com [LAB 27](labs/LAB_27.md).

## Evolução 28 — Integração final, DataOps e revisão

- Qual trade-off principal?

- Onde há risco de perda/duplicação?

- Como demonstrar custo e reparabilidade?

**Desafio de explicação:** descreva como verificou relatório final com evidências, comandos de reprodução, status por serviço, custos estimados/reais quando disponíveis e limitações; demo local end-to-end. Compare com [LAB 28](labs/LAB_28.md).

# Gabarito sintético: pontos esperados (consulte depois de responder)

| Evolução | Respostas esperadas na ordem das perguntas |
|---|---|
| 01 | Role é identidade assumível; policy descreve permissões; SCP restringe máximo. Budgets alerta com atraso. Isolamento por contas, perfis, roles, stacks e tags. |
| 02 | QoS1 admite duplicatas; dedup por ID. Desativar certificado e desvincular policy/thing autorizadamente. Thing é representação; certificado autentica. |
| 03 | asyncio ajuda I/O concorrente; CPU intensiva exige outra estratégia. Backpressure limita produtor quando consumidor atrasa. Spool = taxa × bytes × tempo offline + margem, com política de overflow. |
| 04 | Kinesis retém fluxo para replay e vários consumidores; SQS distribui tarefas e ack. Key desbalanceada concentra tráfego. Ordem de ingestão não é event time nem ordem global. |
| 05 | Firehose otimiza entrega, não consumo independente com replay. Buffer acumula até condições configuradas e aumenta latência. Device gera alta cardinalidade e arquivos pequenos. |
| 06 | Event time é instante medido; processing é execução. Watermark estima progresso temporal e define tolerância de atrasos. Idempotência, checkpoint e retry parcial. |
| 07 | Reconciliar IDs/contagens com confirmação, spool, Bronze e quarentena. Percentis revelam cauda. Custo depende de bytes, requests, capacidade, retenção e fan-out; medir e calcular. |
| 08 | Arquivo guarda dados; tabela gerencia metadados/snapshots/transações. Compactação reduz overhead. Particionar por padrão de consulta e cardinalidade controlada. |
| 09 | S3 armazena; catálogo descreve. Crawler pode inferir schema errado ou juntar prefixos indevidos. LIMIT não garante menos leitura. |
| 10 | Shuffle redistribui dados; narrow opera sem redistribuição geral. Skew exige identificar keys e ajustar distribuição/joins. Schema explícito é contrato estável. |
| 11 | Iceberg adiciona snapshots, metadados, evolução e commits ACID. Usar controle de concorrência e retry de conflitos; dedup. Bookmarks controlam progresso, não unicidade. |
| 12 | CDC replica alterações; snapshot captura estado. Tombstone e sequência preservam deletes. As-of respeita associação e validade no momento do evento. |
| 13 | Fatos com grains diferentes multiplicam linhas. LAG lê valor anterior; SUM OVER calcula acumulado/janela. Partições, formatos colunares, projeção e workgroups. |
| 14 | DQ avalia validade/confiabilidade do conteúdo; observabilidade avalia comportamento do pipeline e freshness. IAM autorização AWS; LF controle granular em dados catalogados. MWAA quando DAGs complexas/ecossistema Airflow justificarem custo. |
| 15 | SK diferencia itens dentro da PK e range queries. TTL é assíncrono. Conditional write por ordenação determinística de evento. |
| 16 | SQS é fila; SNS fan-out; EventBridge roteia eventos por regras. Visibility evita processamento concorrente durante lease, mas admite retry. Histerese/cooldown/dedup. |
| 17 | Socket.IO inclui protocolo, reconexão e rooms além de WebSocket. Redis Pub/Sub não garante replay. Voltar ao snapshot versionado e ignorar deltas velhos. |
| 18 | Agregação evita custo, saturação e renderizações. Virtualizar lista, buffer limitado. Stale indica dado antigo/desconectado, não necessariamente ativo parado. |
| 19 | OLTP transações/lookup; OLAP agregações. Redshift se warehouse/workload repetido justificam capacidade. Freshness=atualidade, accuracy=correção. |
| 20 | SLI medição, SLO meta, SLA compromisso. CloudWatch observa; CloudTrail audita atividade. Device_id, event_id e trace_id em dimensões multiplicam custo/cardinalidade. |
| 21 | Task role é aplicação; execution role é agente ECS. ALB roteia conexões; polling precisa afinidade com vários servidores. Avaliar nó único, Redis, dependências e recuperação. |
| 22 | Correlação não prova causa. Mediana é robusta a extremos. Regimes diferentes têm distribuições distintas. |
| 23 | Random split vaza padrões temporais/mesmos ativos. Janela causal só usa dados disponíveis até instante alvo. Scaling depende do modelo e deve ser fit apenas train. |
| 24 | Score não é probabilidade calibrada. Limiar define trade-off recall/precision. Treinar comportamento normal auxilia identificar desvios; avaliar contaminação. |
| 25 | PR-AUC/average precision enfatizam classe rara e falsos positivos. Drift é alteração nos dados/relações/desempenho. Informação futura não está disponível na inferência. |
| 26 | Batch processa arquivos em jobs; endpoint responde online e pode cobrar ocioso. Monitorar distribuição, métricas com rótulos e qualidade. Versões compatíveis evitam train/serve skew. |
| 27 | RAG busca informação contextual; fine-tuning altera parâmetros/comportamento. Validar tool args, allowlist e fontes não confiáveis. SQL livre pode vazar tenant, alterar dados/custar caro; usar templates read-only limitados. |
| 28 | Resposta deve citar ADR e evidências próprias; identificar fronteiras de retry/commit. Demonstrar através de inventário, preço por unidade, teste de falha, tempos de recuperação e reconciliação. |
