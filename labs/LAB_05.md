# LAB 05 — Firehose e S3 Bronze

**Tempo:** 4h. **Pré-requisito:** [LAB_04.md](LAB_04.md).

## Objetivo e teoria (45 min)

Investigar buffer, compressão, prefixos, erros, S3 lifecycle. Explique em voz alta o papel de cada componente no fluxo da [arquitetura](../ARCHITECTURE.md), como escala, falha, custa e se integra. Compare com uma alternativa. Leituras gratuitas:

- https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html

- https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html

## Preparação (antes de alterar arquivos)

- Leia [AGENTS](../AGENTS.md), [contratos](../DATA_CONTRACTS.md), [custos](../COST_CONTROL.md) e PROGRESS. Examine os resultados anteriores e registre o baseline.

- Use fixtures sintéticas e versões compatíveis; o Codex deve propor os arquivos e comandos antes de executar, sem criar serviços automaticamente.

## Implementação obrigatória local (120 min, compartilhada com POC se aprovada)

1. Implementar consumidor Bronze JSONL gzip local, rotação por tamanho/tempo, metadados e checksum.

2. manter raw imutável, validar separadores.

3. escrever incoming por hora de ingestão e erros separados.

4. medir arquivos pequenos.

### Entregáveis de código/artefatos sugeridos

- `pipelines/bronze/writer.py`

- `infra/firehose_stack.py`

- `tests/test_bronze.py`

Os caminhos são alvos a implementar, não arquivos prontos. Se optar por outra estrutura, documente equivalência.

## Extensão AWS (condicional, cabe no mesmo bloco de prática)

Calcule e obtenha autorização antes de executar qualquer mutação. Se não couber nas 4h, priorize o núcleo local e registre CLOUD SKIP. Verifique região, cotas, preço e política antes de escolher o serviço.

1. Criar bucket exclusivo apenas se SCP permite, Block Public Access e criptografia.

2. Firehose com Kinesis source e destino S3, role mínima.

3. confirmar configuração de newline/transform.

4. aws firehose describe-delivery-stream e aws s3 ls no prefixo autorizado. Aguardar buffer.

## Testes e investigação (45 min)

1. Descompactar arquivos, parse linha a linha.

2. reconciliação multiset IDs incluindo duplicates.

3. simular falha de escrita e retry sem perda.

4. validar prefixo horário.

Execute testes existentes novamente; salve comando, exit code, entradas e resultado sanitizado em evidence/. Se algum critério falhar, registrar a falha e corrigir ou justificar pendência.

## Critérios de aceitação

- [ ] Bronze preserva 100% eventos confirmados no teste e contabiliza duplicados; erro de entrega demonstrado em mock; sem bucket público.

- [ ] Testes do dia e regressão executados com evidência, ou falha/skip explícitos.

- [ ] Código/configuração reproduzíveis e sem segredos; ADR quando houver escolha; recursos inventariados.

- [ ] Separar resultado local, mock e cloud. A aprovação local não implica aprovação da AWS.

## Fechamento e revisão (30 min)

- Por que Firehose não substitui Kinesis?

- Como buffer afeta latência?

- Por que evitar partição por device?

- Registre o que foi aprendido e o que não foi verificado em ../PROGRESS.md (inclua custo, recursos ativos, próximo passo). Para recursos cloud, execute revisão e teardown seguro conforme [TEARDOWN](../TEARDOWN.md) após confirmar IDs; retenção excepcional apenas autorizada.

## Prompt diário para Codex

> Execute exclusivamente LAB_05.md seguindo AGENTS.md. Apresente conceitos e plano, implemente núcleo local com testes, proponha extensão AWS sem deploy automático, mostre evidências, questões de revisão e atualize PROGRESS. Pare ao final.
