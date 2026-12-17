# LAB 02 — IoT Core, MQTT e identidade

**Tempo:** 4h. **Pré-requisito:** [LAB_01.md](LAB_01.md).

## Objetivo e teoria (45 min)

Investigar MQTT QoS, mTLS X.509, things, rules, offline e reconnect. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/iot/latest/developerguide/what-is-aws-iot.html

- https://docs.aws.amazon.com/iot/latest/developerguide/x509-client-certs.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Instalar SDK Python AWS IoT v2 ou Paho para adaptador local.

2. subir broker Mosquitto loopback ou Docker isolado.

3. implementar publisher e subscriber para etdp/tenant/device/telemetry, validar contrato e identidade do tópico.

4. testar QoS1 e retransmissão estável.

5. modelar spool local com limite de disco.

### Entregáveis de código/artefatos sugeridos

- `simulators/publisher.py`

- `ingestion/mqtt_adapter.py`

- `tests/test_mqtt.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar thing/certificado/policy limitada ao client ID e tópico, configurar endpoint obtido com aws iot describe-endpoint --endpoint-type iot:Data-ATS.

2. usar CA confiável e chave fora do Git.

3. enviar 10 mensagens com autorização prévia. Revisar Greengrass/Shadow/Defender.

## Testes e investigação (45 min)

1. Tentar publicação fora do tópico autorizado.

2. desconectar e reconectar.

3. repetir ID.

4. conferir subscriber e negar divergências tenant/device.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] 10 eventos recebidos, IDs preservados; identidade inválida não entra no fluxo confiável; prova local e TLS cloud separados.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- QoS1 significa exatamente uma vez?

- Como revogar um dispositivo?

- Por que diferenciar thing e certificado?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_02.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
