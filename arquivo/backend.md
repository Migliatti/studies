# Roadmap de Estudos: Backend Mínimo Viável (TypeScript + IA)

> **Arquivada em 23/12/2026.** A grade atual está no [README](../README.md). Os caminhos abaixo (`./notas/`, `projetos/`) são os da época, relativos à raiz do repositório; as notas hoje estão em [notas/](notas/).

Repositório pessoal para acompanhar meu progresso, registrar anotações e guardar projetos práticos rumo à primeira vaga de desenvolvimento backend.

> **Meta:** Dominar uma ferramenta por etapa, construir algo prático em cada fase e evitar arquitetura distribuída antes de ter uma API completa em produção.
>
> **Ritmo:** prazos assumem ~12–15h/semana, já incluindo ~2h da trilha de lógica. Se uma fase ultrapassar o prazo máximo em 50% ou mais (ex.: 6 semanas viram 9), cortar escopo opcional em vez de estender indefinidamente.

---

## Estrutura Sugerida para Este Repositório

```text
studies/
├── README.md                  # Este checklist principal
├── notas/                     # Resumos em Markdown com minhas palavras
│   ├── 00-logica.md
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
- [ ] **OWASP Top 10 para Aplicações LLM:** [genai.owasp.org/llm-top-10](https://genai.owasp.org/llm-top-10/) — Riscos como *Prompt Injection* e *Excessive Agency* ao integrar IA em backends.
- [ ] Registrar prompts úteis, erros encontrados em código gerado e lições em `./notas/06-ia-workflow.md` (atualizar em todas as fases).

---

## Trilha Paralela: Lógica e Estruturas de Dados

**Objetivo:** Preparar para testes técnicos de entrevistas.

**Carga:** ~2h/semana (2–3 exercícios) durante todas as fases, já contada no ritmo do topo.

- [ ] Arrays, strings e hash maps
  - Estudar em: [javascript.info — Arrays](https://javascript.info/array), [Strings](https://javascript.info/string) e [Map e Set](https://javascript.info/map-set)
  - Teoria (custo das operações): [Hello Algo — Hashing](https://www.hello-algo.com/en/chapter_hashing/)
- [ ] Pilhas e filas
  - Estudar em: [Hello Algo — Stack and Queue](https://www.hello-algo.com/en/chapter_stack_and_queue/)
- [ ] Recursão
  - Estudar em: [javascript.info — Recursion and stack](https://javascript.info/recursion)
- [ ] Ordenação e busca binária
  - Estudar em: [Hello Algo — Sorting](https://www.hello-algo.com/en/chapter_sorting/) e [Binary Search](https://www.hello-algo.com/en/chapter_searching/binary_search/)
  - Visualizar passo a passo: [VisuAlgo](https://visualgo.net/en)
- [ ] Noção de Big-O
  - Estudar em: [Hello Algo — Complexity Analysis](https://www.hello-algo.com/en/chapter_computational_complexity/)
  - Tabela de consulta: [Big-O Cheat Sheet](https://www.bigocheatsheet.com/)
  - Praticar em: [Beecrowd](https://judge.beecrowd.com/), [LeetCode](https://leetcode.com/), [NeetCode Roadmap](https://neetcode.io/roadmap)
- [ ] Registrar padrões resolvidos em `./notas/00-logica.md`.

---

## Fase 1: Fundamentos (Web, Linux e Git)

**Objetivo:** Entender como a internet transporta requisições e dominar o terminal e o controle de versão.

**Prazo estimado:** 2–3 semanas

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

**Prazo estimado:** 4–5 semanas

- [ ] **TypeScript (tipos, interfaces, generics, union types, `tsconfig.json` em modo `strict`)**
  - Estudar em: [TypeScript Handbook (PT-BR)](https://www.typescriptlang.org/pt/docs/handbook/)
- [ ] **Node.js 26 LTS (Event Loop, programação assíncrona, `fs`, `node:http`, módulos ESM, *type stripping* nativo)**
  - Estudar em: [Node.js Learn](https://nodejs.org/learn)
  - Como rodar TypeScript: `node src/server.ts` (*type stripping* nativo) + `tsc --noEmit` para checar tipos; imports locais com extensão `.ts`
  - Atenção: *type stripping* não suporta `enum`, `namespace` nem parameter properties — ative `erasableSyntaxOnly` e `allowImportingTsExtensions` no `tsconfig` (o segundo é necessário para o `tsc --noEmit` aceitar imports `.ts`)
  - Guia geral: [Roadmap Node.js (roadmap.sh)](https://roadmap.sh/nodejs)
- [ ] **Framework HTTP — escolha: [Express 5](https://expressjs.com/)**
  - Para depois do projeto final: [Fastify](https://fastify.dev/) (performance/schemas), [Hono](https://hono.dev/) (edge), [NestJS](https://docs.nestjs.com/) (corporativo)
- [ ] **Configuração por variáveis de ambiente (`.env` no `.gitignore`, `.env.example` versionado, validação das variáveis com Zod na inicialização, 12-factor)**
  - Estudar em: [The Twelve-Factor App](https://12factor.net/)
- [ ] **Testes desde o primeiro endpoint com Vitest (+ Supertest para rotas HTTP)**
  - Estudar em: [Vitest Guide](https://vitest.dev/guide/) e [Supertest](https://github.com/ladjs/supertest)

**Prática da Fase 2:**
- [ ] Criar um servidor HTTP puro com Node.js + TypeScript sem frameworks (para entender `req` e `res`).
- [ ] Criar uma API CRUD básica com Express 5.
- [ ] Escrever testes Vitest para cada rota do CRUD.
- [ ] Registrar aprendizados em `./notas/02-ts-nodejs.md`.

---

## Fase 3: Camada de Dados (SQL, PostgreSQL e ORM)

**Objetivo:** Dominar modelagem relacional e consultas SQL antes de depender de abstrações.

**Prazo estimado:** 3–4 semanas

- [ ] **SQL Puro (`SELECT`, `JOIN`, agregações, normalização, índices, transações ACID, `EXPLAIN` e problema N+1)**
  - Praticar no navegador: [SQLBolt](https://sqlbolt.com/)
- [ ] **PostgreSQL (instalação, criação de tabelas, chaves estrangeiras, migrações)**
  - Estudar em: [Tutorial Oficial do PostgreSQL](https://www.postgresql.org/docs/current/tutorial.html)
  - Rodar localmente com o instalador oficial ou `docker run --name pg -e POSTGRES_PASSWORD=postgres -p 127.0.0.1:5432:5432 -d postgres` (no Windows: Docker Desktop com WSL2)
- [ ] **ORM / Query Builder em TypeScript (escolher 1)**
  - Foco em controle SQL e leveza: [Drizzle ORM com PostgreSQL](https://orm.drizzle.team/docs/get-started-postgresql)
  - Foco em schema-first e abstração: [Prisma ORM Docs](https://www.prisma.io/docs)

**Prática da Fase 3:**
- [ ] Conectar a API da Fase 2 ao PostgreSQL e modelar pelo menos 2 tabelas relacionadas (ex.: `users` e `orders`).
- [ ] Testar as queries/repositórios com Vitest contra um banco PostgreSQL de teste separado (ex.: um segundo database local ou um contêiner próprio), nunca contra o banco de desenvolvimento. Na Fase 5 esse setup é automatizado com Testcontainers.
- [ ] Registrar queries úteis e conceitos em `./notas/03-banco-de-dados.md`.

---

## Fase 4: APIs REST, Validação e Segurança

**Objetivo:** Construir contratos confiáveis, validar entradas e proteger a aplicação contra falhas comuns.

**Prazo estimado:** 5–6 semanas

- [ ] **Design de APIs REST (recursos no plural, paginação, idempotência, versionamento `/v1`, códigos HTTP)**
- [ ] **Documentação de Contratos (OpenAPI / Swagger)**
  - Estudar em: [Swagger / OpenAPI Specification](https://swagger.io/docs/specification/about) e [OpenAPI Learn](https://learn.openapis.org)
- [ ] **Validação de Schemas e Tipagem em Runtime**
  - Estudar em: [Zod Documentation](https://zod.dev/)
- [ ] **Autenticação e Autorização (hash de senha com Argon2/bcrypt, JWT com expiração curta + refresh token e revogação, noções de OAuth2, RBAC)**
- [ ] **Rate limiting com Redis (proteger login e rotas públicas contra abuso)**
  - Estudar em: [Redis Docs](https://redis.io/docs/latest/) e [Redis Tutorials](https://redis.io/tutorials/)
- [ ] **Cache com Redis (TTL e invalidação ao escrever) — só depois de medir uma rota lenta**
- [ ] **Falha do Redis (decisão documentada):** o cache falha aberto (a API segue sem cache); o rate limiter falha fechado nas rotas sensíveis (login retorna `503` em vez de liberar tentativas ilimitadas) e registra erro nos logs
- [ ] **Tratamento de erros centralizado (middleware de erro, classes de erro, respostas padronizadas sem stack trace)**
- [ ] **Logs estruturados com Pino (com `redact` para `Authorization`, senhas e tokens)**
  - Estudar em: [Pino](https://getpino.io/)
- [ ] **Segurança Web (OWASP Top 10:2025)**
  - Estudar em: [OWASP Top 10:2025 Oficial](https://top10.owasp.org/2025/)
  - Checklist mínimo: Controle de acesso no servidor + prevenção a SSRF (A01), dependências atualizadas (A03), queries parametrizadas contra SQL Injection (A05), tratamento explícito de exceções *fail-closed* sem vazar stack traces (A10).

**Prática da Fase 4:**
- [ ] Proteger rotas com JWT (access token curto + refresh token com revogação) e validar payloads com Zod.
- [ ] Testar autenticação (login válido/inválido, token expirado, refresh, token revogado, acesso negado a recurso de outro usuário) e validação Zod contra o banco de teste.
- [ ] Adicionar rate limiting com Redis no login.
- [ ] Medir uma rota de leitura (`EXPLAIN ANALYZE` + [autocannon](https://github.com/mcollina/autocannon)) e, se estiver lenta, adicionar cache com invalidação.
- [ ] Gerar especificação OpenAPI/Swagger para os endpoints.
- [ ] Anotar um checklist de segurança próprio em `./notas/04-apis-seguranca.md`.

---

## Fase 5: Testes Automatizados, Docker e CI/CD

**Objetivo:** Os testes Vitest já existem desde a Fase 2; aqui o foco é automatizar o banco de teste com Testcontainers, medir cobertura, rodar tudo em CI e publicar a aplicação.

**Prazo estimado:** 4–5 semanas

- [ ] **Cobertura de testes (`vitest --coverage`, meta mínima de 70% nas regras de negócio)**
  - Jest: só conhecer a sintaxe (muito parecida com Vitest), pois aparece em vagas. Vitest continua sendo a única ferramenta usada: [Jest Getting Started](https://jestjs.io/docs/getting-started)
- [ ] **Testes com Banco Real em Contêiner**
  - Estudar em: [Testcontainers para Node.js](https://testcontainers.com/guides/getting-started-with-testcontainers-for-nodejs/)
- [ ] **Conteinerização (Dockerfile e `docker-compose.yml` para API + Postgres + Redis)**
  - Estudar em: [Docker Learn](https://docs.docker.com/learn/)
- [ ] **CI/CD Básico (rodar lint e testes automaticamente a cada `push` / PR)**
  - Estudar em: [GitHub Actions Docs](https://docs.github.com/en/actions)
- [ ] **Deploy em produção (segredos no painel do provedor, health check, PostgreSQL e Redis gerenciados)**
  - Opções: [Render](https://render.com/docs), [Fly.io](https://fly.io/docs/), [Railway](https://docs.railway.com/)

**Prática da Fase 5:**
- [ ] Criar `Dockerfile` + `docker-compose.yml` subindo API, PostgreSQL e Redis com um comando.
- [ ] Substituir o banco de teste manual por Testcontainers e rodar a suíte de integração contra PostgreSQL real.
- [ ] Configurar workflow no `.github/workflows/` para rodar os testes automaticamente.
- [ ] Atingir ≥ 70% de cobertura nas regras de negócio e exibir o relatório no CI.
- [ ] Publicar a API com URL pública, PostgreSQL e Redis gerenciados.
- [ ] Registrar comandos essenciais em `./notas/05-testes-docker.md`.

---

## Projeto Final de Portfólio (Para Substituir o "Todo App")

**Objetivo:** Ter 1 projeto completo no GitHub que prove maturidade de engenharia para recrutadores.

**Prazo estimado:** 5–6 semanas

Ideia sugerida: **API de Gestão de Assinaturas**, **Sistema de Controle Financeiro Multiusuário** ou **Backend de Pedidos/Reservas**.

- [ ] Node.js 26 LTS + TypeScript (`strict: true`) + Express 5
- [ ] PostgreSQL (Drizzle ou Prisma) com migrações versionadas
- [ ] Autenticação JWT + senhas com Argon2 ou bcrypt + controle de acesso no servidor
- [ ] Validação de entrada com Zod e tratamento padronizado de erros
- [ ] Redis para *rate limiting* no login (e cache apenas se a medição feita na Fase 4 justificar)
- [ ] Documentação OpenAPI/Swagger funcional
- [ ] Testes automatizados com Vitest (cobertura ≥ 70% nas regras de negócio) + banco real via Testcontainers
- [ ] Docker Compose + GitHub Actions funcionando
- [ ] Deploy em produção com URL pública no README
- [ ] Logs estruturados e `README.md` profissional (arquitetura, decisões técnicas e como rodar)

---

## Certificações e Badges

> Na minha avaliação, complementam o aprendizado e o portfólio; a entrevista ainda testa se eu sei explicar o que fiz. Esta seção, como a Trilha Paralela, vale em todas as fases e **não define a fase atual** — os checkboxes daqui não contam como pendência de nenhuma fase, mesmo os marcados com "Fase N" ou "Qualquer fase".
>
> Levantamento feito em 16/12/2026. Conversão ilustrativa: dólar PTAX de 11/12/2026 (≈ R$ 5,74) + IOF 3,5% ≈ **R$ 5,94 por US$**; o valor cobrado no cartão pode variar. **Reconferir preço, regras e status no site oficial antes de se inscrever ou pagar.**

### Badges gratuitos

- [ ] **Fase 1 — [LFS101: Introduction to Linux](https://training.linuxfoundation.org/training/introduction-to-linux/)** (Linux Foundation) — badge com prova final, segundo a [página do badge no Credly](https://www.credly.com/org/the-linux-foundation/badge/lfs101-introduction-to-linux) em 16/12/2026.
- [ ] **Fase 1 — Claude Code in Action / Claude Code 101** (Anthropic Academy) — catálogo em [anthropic.com/learn](https://anthropic.com/learn).
- [ ] **Fase 2 — Building with the Claude API** (Anthropic Academy) — catálogo em [anthropic.com/learn](https://anthropic.com/learn).
- [ ] **Fase 4 — [Postman API Fundamentals Student Expert](https://www.postman.com/student-program)** (Postman) — status do curso e emissão do badge não verificados em 16/12/2026; conferir na página oficial.
- [ ] **Fase 4 — Introduction to MCP** (Anthropic Academy) — catálogo em [anthropic.com/learn](https://anthropic.com/learn).
- [ ] **Qualquer fase — [freeCodeCamp: Back End Development and APIs](https://www.freecodecamp.org/learn)** — conteúdo atual não verificado em 16/12/2026; conferir se o currículo está completo.

### Certificações com prova

- [ ] **Fase 1 — [GitHub Foundations (GH-900)](https://learn.microsoft.com/credentials/certifications/github-foundations)** — US$ 49 na [página de inscrição do GitHub](https://examregistration.github.com/exam/GHF) em 16/12/2026 (≈ R$ 291); a Microsoft Learn informa que o preço varia por país. Isenção para estudante do GitHub Education anunciada no [GitHub Blog](https://github.blog/news-insights/company-news/students-start-building-your-skills-with-the-github-foundations-certification/) — conferir se ainda vale.
- [ ] **Fase 5 — [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)** — US$ 100 segundo o [FAQ de certificação da AWS](https://aws.amazon.com/certification/faq/) (≈ R$ 594).
- [ ] **Depois do projeto final — [OpenJS Node.js Application Developer (JSNAD)](https://training.linuxfoundation.org/certification/jsnad)** — status e preço atuais não verificados em 16/12/2026 (último preço visto em fonte não oficial: ~US$ 375 ≈ R$ 2.228); conferir na página oficial.
- [ ] **Opcional — Claude Certified Architect – Foundations** — US$ 125 em fontes não oficiais (≈ R$ 743); elegibilidade não verificada em 16/12/2026 (pode exigir vínculo com o Claude Partner Network); conferir no [FAQ de certificações da Anthropic](https://anthropic-partners.skilljar.com/page/faq-certifications).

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