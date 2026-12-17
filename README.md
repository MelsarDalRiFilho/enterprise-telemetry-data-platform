# Enterprise Telemetry Data Platform (ETDP) — AWS

Projeto de referência para engenheiro de dados/arquitetura: telemetria de ativos móveis, integração ERP, lakehouse, operação em tempo real, BI e IA. Duração sugerida: 4 h/dia × 28 = 112 h. Os laboratórios são especificações de implementação para o Codex, não código de uma plataforma concluída. Não há credenciais nem recursos AWS provisionados neste pacote.

## Identidade do projeto
- Nome: Enterprise Telemetry Data Platform.
- Sigla: ETDP.
- Repositório e workspace: `enterprise-telemetry-data-platform`.
- Propósito: plataforma corporativa de dados de telemetria de ativos conectados (móveis ou fixos), integrando ingestão, streaming, lakehouse, dados empresariais, monitoramento, analytics e IA.
- Tagline: From connected assets to business intelligence.


## Comece aqui (Ubuntu 24 + VS Code)
1. Extraia o ZIP em um diretório novo e abra a pasta `enterprise-telemetry-data-platform` no VS Code.
2. Leia [AGENTS.md](AGENTS.md), [ROADMAP.md](ROADMAP.md), [ARCHITECTURE.md](ARCHITECTURE.md), [DATA_CONTRACTS.md](DATA_CONTRACTS.md) e [COST_CONTROL.md](COST_CONTROL.md).
3. No terminal: `git init` (somente se ainda não houver repositório); `python3 scripts/generate_fixtures.py`; `python3 -m unittest discover -s tests -v`.
4. Abra o Codex no workspace e use o prompt abaixo. Não é necessário criar os 28 laboratórios de uma vez.

```text
Leia AGENTS.md, README.md, ARCHITECTURE.md, DATA_CONTRACTS.md, COST_CONTROL.md,
TEARDOWN.md e labs/LAB_01.md. Execute somente o laboratório 01.
Primeiro explique conceitos, apresente plano de arquivos, permissões, região,
estimativa de custo e alternativas locais. Não altere a AWS sem minha aprovação.
Implemente a trilha local e rode os testes. Mostre evidências e lacunas; atualize
PROGRESS.md. Encerre com perguntas de revisão e espere meu comando para avançar.
```

Nos próximos dias substitua LAB_01 por LAB_02 etc. Use uma conversa por módulo/dia quando conveniente; o contexto durável está no repositório. Os arquivos de código serão criados durante os labs. Com 4 horas, implemente o núcleo obrigatório em escala pequena; POCs cloud extras são opcionais. Se o dia ficar incompleto, registre a lacuna em vez de declarar sucesso sem evidência.

## Arquivos
- ROADMAP: sequência e checkpoints; AWS_SERVICES: mapa de serviços e alternativas.
- labs/: 28 instruções específicas, com leituras, tarefas, testes, resultado e saída.
- REVIEW_QUESTIONS: banco de questões e orientação de respostas.
- fixtures/, schemas/, scripts/, tests/: dados sintéticos reproduzíveis e teste inicial.
- COST_CONTROL, TEARDOWN: limites e remoção segura; PROGRESS: diário.

Verifique versões, disponibilidade regional, preços e restrições atuais antes de criar serviços. Leituras oficiais são gratuitas; execução AWS pode ser cobrada. Use dados sintéticos, nunca dados corporativos reais.

## Preparação do ambiente local
No Ubuntu 24, verifique `python3 --version`, `git --version`, `aws --version`, `node --version`, `docker --version` e `java -version` conforme o laboratório. Instale Python venv via pacote do sistema se necessário; use `python3 -m venv .venv && source .venv/bin/activate`. Não precisa instalar todas as bibliotecas no primeiro dia. O Codex deve criar requirements/lockfile incrementalmente, executar `python -m pip install -r ...` apenas dentro da venv e verificar versões suportadas pelos runtimes AWS. Para cloud, configurar perfil explícito (por exemplo SSO em conta habilitada) e executar `AWS_PROFILE=... AWS_REGION=... ETDP_EXPECTED_ACCOUNT=... bash scripts/inspect_aws.sh`. O preflight é read-only, não comprova permissão de criação. Não copie chaves privadas ao workspace.
