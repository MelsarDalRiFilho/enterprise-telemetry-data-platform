# Contratos de dados v1 — ETDP

Fonte canônica de exemplo: [schemas/telemetry.v1.schema.json](schemas/telemetry.v1.schema.json).
Eventos originais preservados. UTC RFC3339, ID UUID, versão de contrato. Timestamp de ingestão confiável é adicionado pelo servidor. IDs são strings opacas; tenant faz parte das chaves, não é inferido de asset_id. Device→asset pode mudar: manter validade temporal.

| Campo | Tipo / semântica |
|---|---|
| event_id | UUID estável em retransmissões |
| schema_version | "1.0" |
| tenant_id / device_id / asset_id | identidade e vínculo; autenticação e cadastro conferidos na ingestão/enriquecimento |
| event_time | RFC3339 UTC; instante medido |
| boot_id / sequence_number | sessão do dispositivo e contador crescente dentro da sessão |
| ingestion_time | UTC atribuído na entrada confiável; não consta no payload de dispositivo |
| location.latitude/longitude | graus decimais; coordenadas sintéticas |
| measurements.speed_kmh | km/h >=0 |
| engine_rpm | rpm >=0 |
| temperature_c | graus Celsius |
| battery_voltage | V >=0 |
| odometer_km | km >=0; reset não é deslocamento |
| event_type | telemetry |

Regras do exercício: lat [-90,90], lon [-180,180], speed [0,160], rpm [0,6000], temp [-40,160], tensão [0,40], odômetro >=0. Limites ilustrativos de qualidade, NÃO especificações veiculares. Nulo/ausente, incompatibilidade de versão e tipo errado -> quarentena com reason_code; diferenças de identidade -> rejeição segura. Late = chegada > 120 s após event_time no lab; ainda incluir em Silver e recalcular Gold. Duplicatas preservadas Bronze; em Silver, primeiro evento válido por tenant+event_id (ordem ingestion_time + hash canônico); conflito de conteúdo mesmo ID -> quarentena e investigação. Não confundir anomalia estatística com erro de qualidade.

## Fontes corporativas (CSV)
- assets: tenant_id, asset_id, device_id, model, customer_id, valid_from, valid_to (exclusive, vazio = aberto). Chave tenant+asset+valid_from; SCD2 sem sobreposição.
- maintenance: tenant_id, order_id, asset_id, opened_at, closed_at, component, cost_brl, failure (0/1). Chave tenant+order_id. Custos decimal, BRL, sem dupla contagem. failure sintético; não usar a ordem futura como feature.
- CDC envelope: source, table, op (I,U,D), commit_time, sequence, primary_key, before, after. Dedup por source+table+sequence+key; usar ordem de commit, tombstone para delete, transações e snapshot inicial. Adaptar formato real DMS, não pressupor esse envelope nativo.

## Camadas e serving
- Bronze: payload original + ingestion_time, trusted_topic, record_ref; dados inválidos preservados onde autorizados.
- Silver telemetry: campos planos tipados, event_date, ingestion_time, source_ref, quality_status; chave tenant+event_id. Silver assets SCD2 + maintenance por ordem.
- Gold fact_telemetry, dim_asset, fact_maintenance, agg_asset_daily (tenant_id, asset_id, event_date, telemetry_count, avg_temp_c, distance_km, max_event_time). Distância usa delta não negativo plausível entre medições consecutivas; registrar gaps/reset; para divisão diária, atribuir delta ao dia UTC da medição final (documentar limitação).
- Estado DynamoDB PK TENANT#<id>, SK ASSET#<id> apenas MVP; produção avaliar distribuição e GSI, não concentrar tenant gigante. Campos event_id, event_time, version (ordem monotônica de atualização), measurements, updated_at.
- Alert: alert_id determinístico, tenant_id, asset_id, rule_id, source_event_id, severity, state, opened_at, updated_at, acknowledged_by (opcional). Lifecycle OPEN->ACK->RESOLVED ou OPEN->RESOLVED; reabrir como nova ocorrência. Evento sintético regra temp >105 C em 3 amostras; fechamento <=100 C em 3; cooldown explícito. Apenas didático.
- Socket.IO: `telemetry:update` com tenant_id, asset_id, version, event_time, latest measurements; `alert:update` com alert_id e estado. Snapshot REST `GET /assets/:id/state`, `GET /assets/:id/history?from=&to=`, GET /alerts. Token define tenant; payload não constitui autorização. Snapshots revalidam ao conectar/reconectar.
- ML Prediction: tenant, asset, window_end UTC, model_version, feature_version, anomaly_score, anomalous, scored_at, explanation (opcional). Distinguir score de probabilidade. Não confiar em dados depois de window_end.
