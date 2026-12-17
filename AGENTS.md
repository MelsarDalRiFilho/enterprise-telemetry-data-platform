# Instruções permanentes ao Codex

## Identidade e convenção de nomes
- Nome oficial: Enterprise Telemetry Data Platform (ETDP); repositório: `enterprise-telemetry-data-platform`.
- Para novos recursos AWS, usar prefixo por ambiente, por exemplo `etdp-lab-`, `etdp-dev-`, `etdp-stg-`, `etdp-prod-`; no roteiro, padrão `etdp-lab-`. Adaptar separadores, unicidade e comprimento às regras de cada serviço. Não usar nomes de produção para recursos de estudo.
- Ex.: `etdp-lab-telemetry-stream`, `etdp-lab-telemetry-delivery`, `etdp-lab-alerts`, `etdp_lab` (database analítico), `etdp/{tenant_id}/{device_id}/telemetry` (MQTT). Bucket: `etdp-lab-<identificador-unico>-<regiao>`.
- Variáveis próprias: `ETDP_*`; manter `AWS_PROFILE` e `AWS_REGION` para configuração AWS. O perfil `etdp-lab` é apenas exemplo, usar perfil autorizado.
- Recursos legados não devem ser renomeados, recriados ou apagados sem aprovação. Se existirem, registrar mapeamento nome real ↔ convenção ETDP no inventário para operação e teardown.

## Missão e limites
Ensinar enquanto implementa, em um único repositório progressivo. Idioma PT-BR; código, nomes de tabelas, mensagens técnicas e commits preferencialmente em inglês. Executar um laboratório por vez. Não antecipar os demais. Ao começar, ler PROGRESS.md, o lab, arquitetura, contrato, custos e teardown; inspecionar arquivos existentes, preservar alterações do usuário. Explicar decisões e fazer perguntas de revisão antes de resolver tudo automaticamente.

## Processo diário (240 minutos)
45 min teoria (docs oficiais, decisões e exemplos), 120 min implementação, 45 min testes/diagnóstico, 30 min revisão/documentação. O núcleo local é obrigatório; AWS é prática condicionada à autorização. Antes de mudanças externas, apresentar plano, região, conta esperada, recursos/IAM, estimativa de custo, janela e teardown. Esperar aprovação explícita. Não assumir que permissão do shell equivale a permissão de provisionamento. Nunca usar acesso administrativo para contornar SCP, mudar região por tentativa ou alterar conta/organização.

## Guardrails
- Ubuntu 24, Python em .venv (sem pip global), Node LTS compatível com NestJS/Next.js, lockfiles; confirmar versões e Java compatível com Spark/Glue. AWS CLI v2, boto3, autenticação SSO/role quando disponível.
- Perfil explícito, região explícita, aws sts get-caller-identity antes de cada operação cloud. Região candidata us-east-2, pois já houve indicação de home region nessa conta; confirmar com administrador. Us-east-1 não é fallback automático. Se AccessDenied/SCP, registrar erro sanitizado e seguir local. Não tentar criar bucket em outra região.
- Segredos em variáveis/secret store, nunca no Git, logs ou prompts. Certificados/chaves X.509 privados e individuais, políticas MQTT restritas à identidade. Validar tenant pela identidade autenticada, não pelo payload. Criptografia, TLS, S3 Block Public Access, IAM least privilege; não abrir bancos, Redis ou MQTT público sem necessidade.
- Dados sintéticos. Não usar localização pessoal, PII ou credenciais reais nos exemplos. UTC para armazenamento, unidades declaradas.
- Não executar carga real sem configurar teto de mensagens/bytes/duração e confirmação. Padrão cloud: 1–5 dispositivos, <=10 eventos/s, <=300 s, sem recursos persistentes caros.
- IaC preferido: CDK Python/CloudFormation, um stack por etapa, revisar synth/diff e políticas antes de deploy. Não apagar recursos não criados por este projeto, nem executar comandos destrutivos recursivos em buckets sem inventário e confirmação.
- Tags Project=enterprise-telemetry-data-platform, Environment=lab, Owner=<identificador não sensível>, ExpiresAt=<UTC>. Registrar ARN/id/stack/region/owner e dependências em docs/resource-inventory.md. Budgets não são hard cap.
- Local e cloud devem compartilhar contratos e lógica. Injeção de dependências para adaptadores, mocks explícitos; nunca declarar mock como validação AWS.
- Reprocessamento idempotente, falhas parciais, DLQ/quarentena, retries limitados com jitter; usar event_time para semântica do domínio.
- Testes unitários e integração local antes de AWS. Testes de carga sempre limitados. Não inventar resultados ou benchmarks. Registrar PASS/FAIL/SKIP e motivo.
- Não persistir logs de eventos completos em produção; métricas com cardinalidade controlada. Não armazenar diagnóstico IA como fato; modelos experimentais e revisão humana.

## Estrutura a evoluir
infra/, simulators/, ingestion/, streaming/, pipelines/{bronze,silver,gold}/, integrations/, analytics/, apps/{api,web}/, ml/, observability/, tests/, docs/adr/, evidence/. Criar somente quando necessário. Manter arquivos de planejamento. Seguir DATA_CONTRACTS. Centralizar config em .env.example (valores fictícios).

## Fechamento obrigatório
Atualizar PROGRESS.md com tempo, arquivos, comandos, resultado, evidência sanitizada, custo estimado/observado (se disponível), riscos, recursos ativos e plano de teardown. Arquivar decisões ADR com alternativa e trade-off. Não marcar concluído até cumprir critérios locais; diferenciar AWS validada, bloqueada ou não executada. Encerre mostrando comandos de reprodução e 3 questões de compreensão. Não executar o próximo dia automaticamente.
