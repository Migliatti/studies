# Roadmap de Estudos: Backend Mínimo Viável (TypeScript + IA)

Repositório pessoal para acompanhar meu progresso, registrar anotações e guardar projetos práticos rumo à primeira vaga de desenvolvimento backend.

> **Meta:** Dominar uma ferramenta por etapa, construir algo prático em cada fase e evitar arquitetura distribuída antes de ter uma API completa em produção.

---

## Estrutura Sugerida para Este Repositório

```text
meu-estudo-backend/
├── README.md                  # Este checklist principal
├── notas/                     # Resumos em Markdown com minhas palavras
│   ├── 01-fundamentos.md
│   ├── 02-ts-nodejs.md
│   ├── 03-banco-de-dados.md
│   ├── 04-apis-seguranca.md
│   ├── 05-testes-docker.md
│   └── 06-ia-workflow.md
└── projetos/                  # Código prático de cada fase
    ├── 01-servidor-http-puro/
    ├── 02-api-rest-express/
    └── 03-projeto-portfolio/
```

---

## Como Vou Usar IA nos Estudos (Sem Sabotar Meu Aprendizado)

Como o uso de IA virou linha de base no mercado, mas muitas entrevistas ainda testam raciocínio sem assistência ou pedem para encontrar bugs em código gerado, sigo estas regras:

1. **Regra do 1º rascunho humano:** Escrevo a primeira versão das queries SQL, rotas e testes manualmente antes de pedir ajuda à IA.
2. **IA como revisora e tutora:** Peço para a IA explicar erros, sugerir casos de borda (*edge cases*) e fazer *code review* apontando falhas de segurança.
3. **Validação obrigatória:** Nunca faço commit de código sugerido por IA sem saber explicar linha por linha e sem rodar testes locais.
4. **Treino no modo offline:** Reservo sessões sem autocomplete/chat para praticar lógica, depuração e explicação em voz alta.

### Recursos para Dominar IA no Desenvolvimento
- [ ] **Prompt Engineering Guide:** [promptingguide.ai](https://www.promptingguide.ai/) — Técnicas estruturadas de prompt.
- [ ] **DeepLearning.AI (Cursos Curtos):** [deeplearning.ai/courses](https://www.deeplearning.ai/courses) — Cursos gratuitos sobre prompting, aplicações GenAI e agentes.
- [ ] **Anthropic Academy:** [academy.claude.com/courses](https://academy.claude.com/courses) — Cursos gratuitos sobre Claude Code, MCP, APIs e fluência em IA.
- [ ] **GitHub Copilot Docs:** [docs.github.com/en/copilot](https://docs.github.com/en/copilot) — Boas práticas de assistente no editor.
- [ ] **OWASP Top 10 para LLMs (2026):** [honeyhive.ai/learn/owasp-llm-top-10](https://www.honeyhive.ai/learn/owasp-llm-top-10) — Riscos como *Prompt Injection* e *Excessive Agency* ao integrar IA em backends.

---

## Fase 1: Fundamentos (Web, Linux e Git)

**Objetivo:** Entender como a internet transporta requisições e dominar o terminal e o controle de versão.

- [ ] **Como a Web funciona (HTTP/HTTPS, DNS, métodos, status codes, headers, cookies)**
  - Estudar em: [MDN Web Docs — Visão Geral do HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [ ] **Linux e Linha de Comando (navegação, permissões, processos, logs, SSH, Bash básico)**
  - Estudar em: [Linux Journey](https://linuxjourney.com/)
  - Estudar em: [MIT Missing Semester](https://missing.csail.mit.edu/)
- [ ] **Git e GitHub (modelo de dados, commits, branches, merge, pull requests, resolução de conflitos)**
  - Praticar no navegador: [Learn Git Branching](https://learngitbranching.js.org/)
  - Praticar no GitHub: [GitHub Skills](https://skills.github.com/)
  - Aula MIT (2026): [Missing Semester — Version Control](https://missing.csail.mit.edu/2026/version-control/)
  - Referência completa: [Livro Pro Git](https://git-scm.com/book/en/v2)

**Minhas anotações da Fase 1:**
- [ ] Criar `./notas/01-fundamentos.md` explicando o ciclo completo de uma requisição HTTP com minhas palavras.

---

## Fase 2: TypeScript, Node.js LTS e Framework Web

**Objetivo:** Escrever servidores HTTP tipados e assíncronos usando apenas uma stack base.

- [ ] **TypeScript (tipos, interfaces, generics, union types, `tsconfig.json` em modo `strict`)**
  - Estudar em: [TypeScript Handbook (PT-BR)](https://www.typescriptlang.org/pt/docs/handbook/)
- [ ] **Node.js 24 ou 26 LTS (Event Loop, programação assíncrona, `fs`, `node:http`, módulos ESM, *type stripping* nativo)**
  - Estudar em: [Node.js Learn](https://nodejs.org/learn)
  - Guia geral: [Roadmap Node.js (roadmap.sh)](https://roadmap.sh/nodejs)
- [ ] **Framework HTTP (escolher 1 para começar, depois explorar os demais)**
  - Opção inicial simples: [Express 5](https://expressjs.com/)
  - Opção focada em performance/schemas: [Fastify](https://fastify.dev/)
  - Opção edge/multi-runtime: [Hono](https://hono.dev/)
  - Opção corporativa (pós-base): [NestJS](https://docs.nestjs.com/)

**Prática da Fase 2:**
- [ ] Criar um servidor HTTP puro com Node.js + TypeScript sem frameworks (para entender `req` e `res`).
- [ ] Criar uma API CRUD básica com Express 5 ou Fastify.
- [ ] Registrar aprendizados em `./notas/02-ts-nodejs.md`.

---

## Fase 3: Camada de Dados (SQL, PostgreSQL, ORM e Redis)

**Objetivo:** Dominar modelagem relacional e consultas SQL antes de depender de abstrações.

- [ ] **SQL Puro (`SELECT`, `JOIN`, agregações, normalização, índices, transações ACID, `EXPLAIN` e problema N+1)**
  - Praticar no navegador: [SQLBolt](https://sqlbolt.com/)
- [ ] **PostgreSQL (instalação, criação de tabelas, chaves estrangeiras, migrações)**
  - Estudar em: [Tutorial Oficial do PostgreSQL](https://www.postgresql.org/docs/current/tutorial.html)
- [ ] **ORM / Query Builder em TypeScript (escolher 1)**
  - Foco em controle SQL e leveza: [Drizzle ORM com PostgreSQL](https://orm.drizzle.team/docs/get-started-postgresql)
  - Foco em schema-first e abstração: [Prisma ORM Docs](https://www.prisma.io/docs)
- [ ] **Redis (cache de consultas frequentes, TTL e *rate limiting*)**
  - Estudar em: [Redis Docs](https://redis.io/docs/latest/) e [Redis Tutorials](https://redis.io/tutorials/)

**Prática da Fase 3:**
- [ ] Conectar a API da Fase 2 ao PostgreSQL e modelar pelo menos 2 tabelas relacionadas (ex.: `users` e `orders`).
- [ ] Adicionar cache com Redis em uma rota de leitura.
- [ ] Registrar queries úteis e conceitos em `./notas/03-banco-de-dados.md`.

---

## Fase 4: APIs REST, Validação e Segurança

**Objetivo:** Construir contratos confiáveis, validar entradas e proteger a aplicação contra falhas comuns.

- [ ] **Design de APIs REST (recursos no plural, paginação, idempotência, versionamento `/v1`, códigos HTTP)**
- [ ] **Documentação de Contratos (OpenAPI / Swagger)**
  - Estudar em: [Swagger / OpenAPI Specification](https://swagger.io/docs/specification/about) e [OpenAPI Learn](https://learn.openapis.org)
- [ ] **Validação de Schemas e Tipagem em Runtime**
  - Estudar em: [Zod Documentation](https://zod.dev/)
- [ ] **Autenticação e Autorização (hash de senha com Argon2/bcrypt, JWT, noções de OAuth2, RBAC)**
- [ ] **Segurança Web (OWASP Top 10:2025)**
  - Estudar em: [OWASP Top 10:2025 Oficial](https://top10.owasp.org/2025/)
  - Checklist mínimo: Controle de acesso no servidor + prevenção a SSRF (A01), dependências atualizadas (A03), queries parametrizadas contra SQL Injection (A05), tratamento explícito de exceções *fail-closed* sem vazar stack traces (A10).

**Prática da Fase 4:**
- [ ] Proteger rotas com JWT e validação de payloads via Zod.
- [ ] Gerar especificação OpenAPI/Swagger para os endpoints.
- [ ] Anotar um checklist de segurança próprio em `./notas/04-apis-seguranca.md`.

---

## Fase 5: Testes Automatizados, Docker e CI/CD

**Objetivo:** Garantir que as regras de negócio funcionam contra um banco real e empacotar a aplicação.

- [ ] **Testes Unitários e de Integração**
  - Moderno/rápido com ESM: [Vitest Guide](https://vitest.dev/guide/)
  - Amplamente pedido em vagas: [Jest Getting Started](https://jestjs.io/docs/getting-started)
- [ ] **Testes com Banco Real em Contêiner**
  - Estudar em: [Testcontainers para Node.js](https://testcontainers.com/guides/getting-started-with-testcontainers-for-nodejs/)
- [ ] **Conteinerização (Dockerfile e `docker-compose.yml` para API + Postgres + Redis)**
  - Estudar em: [Docker Learn](https://docs.docker.com/learn/)
- [ ] **CI/CD Básico (rodar lint e testes automaticamente a cada `push` / PR)**
  - Estudar em: [GitHub Actions Docs](https://docs.github.com/en/actions)

**Prática da Fase 5:**
- [ ] Criar `Dockerfile` + `docker-compose.yml` subindo API, PostgreSQL e Redis com um comando.
- [ ] Configurar workflow no `.github/workflows/` para rodar os testes automaticamente.
- [ ] Registrar comandos essenciais em `./notas/05-testes-docker.md`.

---

## Projeto Final de Portfólio (Para Substituir o "Todo App")

**Objetivo:** Ter 1 projeto completo no GitHub que prove maturidade de engenharia para recrutadores.

Ideia sugerida: **API de Gestão de Assinaturas**, **Sistema de Controle Financeiro Multiusuário** ou **Backend de Pedidos/Reservas**.

- [ ] Node.js 24/26 LTS + TypeScript (`strict: true`) + Express 5 ou Fastify
- [ ] PostgreSQL (Drizzle ou Prisma) com migrações versionadas
- [ ] Autenticação JWT + senhas com Argon2 ou bcrypt + controle de acesso no servidor
- [ ] Validação de entrada com Zod e tratamento padronizado de erros
- [ ] Redis para cache e *rate limiting*
- [ ] Documentação OpenAPI/Swagger funcional
- [ ] Testes automatizados (Vitest ou Jest) + banco real via Testcontainers
- [ ] Docker Compose + GitHub Actions funcionando
- [ ] Logs estruturados e `README.md` profissional (arquitetura, decisões técnicas e como rodar)

---

## O Que Adiar (Pós-Primeira Vaga / Nível Pleno)

Não tente aprender tudo abaixo antes de concluir as Fases 1 a 5:
- [ ] Microsserviços, Domain-Driven Design (DDD) completo e arquiteturas distribuídas
- [ ] Mensageria pesada (Apache Kafka, RabbitMQ)
- [ ] Kubernetes, Terraform e bancos NoSQL especializados (MongoDB, Elasticsearch, Cassandra)
- [ ] Observabilidade avançada (Prometheus, Grafana, OpenTelemetry)

---

## Alternativas Relacionadas (Caso Queira Avaliar ou Migrar Depois)

Se notar alta concorrência em vagas júnior de Node.js ou quiser ampliar seu leque após dominar os fundamentos, estes são os pontos de partida oficiais das principais alternativas:

| Stack | Quando faz sentido escolher | Onde começar (Oficial) |
| :--- | :--- | :--- |
| **Java (Spring Boot)** | Foco em bancos, grandes empresas e menor saturação na entrada júnior | [Spring Guides](https://spring.io/guides/) |
| **C# (ASP.NET Core)** | Forte demanda corporativa no Brasil e tipagem robusta | [Microsoft Learn — ASP.NET Core (PT-BR)](https://learn.microsoft.com/pt-br/aspnet/core/get-started?view=aspnetcore-11.0) |
| **Python (FastAPI)** | Interesse em unir desenvolvimento backend com Dados e IA | [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) |
| **Go (Golang)** | Ótima 2ª linguagem para alta performance, concorrência e fintechs | [A Tour of Go](https://go.dev/tour/) e [Go Tutorials](https://go.dev/doc/tutorial/) |

---

## Referência Extra de Roadmap Visual
- [roadmap.sh — Backend Beginner](https://roadmap.sh/backend-beginner)