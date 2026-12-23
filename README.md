# Roadmap de Estudos: Automação e Operações com IA

Repositório pessoal para acompanhar meu progresso, registrar anotações e guardar projetos práticos.

> **Plano:** 12 semanas a 6h (72h, estimativa), de 04/01 a 28/03/2027, com duas semanas de folga até 11/04. A linguagem principal é Python, o custo obrigatório é zero e as fases 1 a 3 melhoram um projeto que já existe: o [n8n-support-triage](https://github.com/Migliatti/n8n-support-triage).
>
> **Regra de prazo:** se uma fase passar 50% do prazo, cortar escopo em vez de esticar.

A grade anterior, de backend com TypeScript, está em [arquivo/backend.md](arquivo/backend.md).

| Fase | Quando | Horas | O que sai dela |
| :--- | :--- | :--- | :--- |
| 0. Aquecimento | 23/12 a 31/12 | blocos de 30 min | Um processo mapeado e lido por outra pessoa |
| 1. Python para automação | 04/01 a 31/01 | 24h | Um script que testa a triagem e gera um relatório |
| 2. SQL | 01/02 a 14/02 | 12h | Os chamados salvos em banco, com 5 perguntas respondidas |
| 3. n8n confiável com IA | 15/02 a 07/03 | 18h | IA e regra fixa comparadas em 30 casos |
| 4. Entrega para alguém | 08/03 a 28/03 | 18h | Uma automação pequena usada por uma pessoa durante uma semana |

---

## Como Vou Usar IA nos Estudos

1. O primeiro rascunho de script, consulta, mapa e prompt é meu.
2. A IA revisa, explica erro e sugere casos que faltaram.
3. Nada entra no repositório se eu não souber explicar.

---

## Fase 0: Aquecimento (23/12 a 31/12)

**Objetivo:** ganhar o hábito com tarefas de 30 minutos.

- [ ] Mapear em até 10 linhas um processo que eu faço no dia a dia, sem IA, em `./notas/mapa-processo.md`
  - 5 min: onde o processo começa e onde termina
  - 12 min: até 10 passos; em cada um, quem faz, o que entra e o que sai
  - 8 min: marcar o passo mais demorado, o que mais dá erro e um que eu não deixaria uma máquina decidir
  - 5 min: mandar para uma pessoa e perguntar "o que você não entendeu?"
- [ ] Ler o [tutorial de BPMN em português](https://lucid.co/pt/diagrama/bpmn/tutorial) (círculo é evento, retângulo é tarefa, losango é decisão)
- [ ] Redesenhar o mapa no [editor do bpmn.io](https://demo.bpmn.io/)
- [ ] Instalar o Python e rodar o primeiro exemplo do livro da fase 1

**Pronto quando:**
- [ ] O desenho está neste repositório, alguém recebeu o mapa e o Python roda no meu computador.

---

## Fase 1: Python para Automação (04/01 a 31/01, 24h)

**Objetivo:** ler arquivo, chamar uma API e salvar o resultado, sem ajuda.

**Recursos (grátis, em inglês):**
- [Automate the Boring Stuff, 3ª edição](https://automatetheboringstuff.com/3e): só os capítulos 1 a 7, 10, 13 (a parte de `requests` e API) e 18
- [Caderno de exercícios do livro](https://inventwithpython.com/automate3workbook/): só os desses capítulos

**Ritmo:**
- [ ] Semana 1: capítulos 1 a 4
- [ ] Semana 2: capítulos 5, 6, 7 e 10
- [ ] Semana 3: capítulos 13 e 18
- [ ] Semana 4: entrega

**Entrega:**
- [ ] Um script que lê pedidos de um CSV, envia cada um ao webhook da triagem e salva as respostas em outro CSV

**Pronto quando:**
- [ ] Explico cada linha e mudo uma regra sem IA.

**Em paralelo, até 31/01:**
- [ ] Achar a pessoa da fase 4

---

## Fase 2: SQL (01/02 a 14/02, 12h)

**Objetivo:** guardar dados e responder perguntas com eles.

**Recursos:**
- [SQLBolt](https://sqlbolt.com/): 18 lições com exercício no navegador, em inglês
- [Neon](https://neon.com/pricing): Postgres com plano grátis permanente e sem cartão

**Entrega:**
- [ ] Os chamados da triagem gravados em duas tabelas ligadas
- [ ] Cinco consultas respondidas (ex.: qual categoria mais estoura o prazo?)

**Pronto quando:**
- [ ] As cinco consultas estão neste repositório, escritas por mim, cada uma com a resposta em uma frase para leigo.

---

## Fase 3: n8n Confiável com IA (15/02 a 07/03, 18h)

**Objetivo:** pôr IA em um passo só e provar se ela ajuda.

**Recursos de n8n** (academia oficial, cadastro grátis, em inglês):
- [ ] [Integrations: APIs & Connected Workflows](https://learn.n8n.io/courses/course-v1:n8n+N8N102+2026H2/about), 4 a 6h
- [ ] [In Practice: AI, Testing & Best Practices](https://learn.n8n.io/courses/course-v1:n8n+N8N103+2026H2/about), 3 a 4h

> Os dois cursos pedem uma instância acessível pela internet, e uma instalação local não é. O [teste grátis do n8n Cloud](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial) dura 14 dias e cobre os dois: ativar só em 15/02.

**Recursos de IA** (grátis, em inglês):
- [ ] [Building effective agents](https://www.anthropic.com/research/building-effective-agents), sobre usar a solução mais simples que funciona
- [ ] [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals), 1h: fazer as aulas (a parte prática pede chave paga, e a entrega abaixo já cobre isso)

**Entrega:**
- [ ] Escrever 30 pedidos inventados e a classificação certa de cada um, antes de rodar
- [ ] Comparar o acerto da regra atual com o da IA
- [ ] Se a IA falhar, a regra assume; se ficar em dúvida, uma pessoa decide
- [ ] Se o fluxo quebrar, eu recebo um aviso

**Pronto quando:**
- [ ] O README da triagem mostra os dois percentuais de acerto e o que acontece em cada falha. Se a regra ganhar da IA, também vale: esse é o resultado.

---

## Fase 4: Entrega para Alguém (08/03 a 28/03, 18h)

**Objetivo:** resolver um problema pequeno de uma pessoa que está esperando.

**Recurso:** nenhum curso novo. Usar os mapas da fase 0 e a triagem como modelo.

**Entrega:**
- [ ] Mapa do processo antes e depois
- [ ] Automação funcionando
- [ ] Guia de uma página e explicação de 10 minutos para quem vai usar
- [ ] Vídeo de 2 minutos para o portfólio, com dados inventados

**Pronto quando:**
- [ ] A pessoa usou por uma semana sem mim do lado, e eu medi o tempo antes e depois. Se a primeira pessoa não topar, fazer para alguém da família ou um amigo.

---

## Softskills: Uma Situação por Semana

- [ ] **Janeiro, perguntar antes de construir:** entender o processo da pessoa sem oferecer solução
- [ ] **Fevereiro, explicar para leigo:** contar um resultado técnico em três frases
- [ ] **Março, avisar cedo:** dizer o que andou, o que travou e do que preciso

Registrar em `./notas/softskills.md`, quatro linhas por vez:

```markdown
## Semana N: habilidade treinada
- Situação:
- O que eu fiz:
- O que aconteceu:
- O que faria diferente:
```

Nada de nome, empresa, cliente ou detalhe que deixe alguém se reconhecer. Se der para adivinhar quem é, não entra.

---

## Custo

Nada é obrigatório pagar. Para a IA da fase 3, a [Groq](https://console.groq.com/docs/rate-limits) tem plano grátis com cerca de 100 pedidos por dia na maioria dos modelos, o que cobre os 30 casos. A API da Claude fica como opção paga (compra mínima de US$ 5).

---

## O Que Ficou para Depois

- **UiPath e Power Automate:** o UiPath já tem [versão para Mac com chip Apple](https://docs.uipath.com/studio/standalone/2026.10/user-guide/studio-on-macos), com limites; o Power Automate para desktop [só roda em Windows](https://learn.microsoft.com/en-us/power-automate/desktop-flows/setup)
- **Curso de processos da Enap:** [Análise e Melhoria de Processos](https://www.escolavirtual.gov.br/cursos/analise-e-melhoria-de-processos-2), grátis, em português, com certificado; são 20h
- **Agentes autônomos, RAG e MCP:** só depois de um fluxo simples medido
- **Excel e Power BI:** se fizerem falta
- **Docker, testes automatizados e a grade de backend:** em [arquivo/backend.md](arquivo/backend.md)
- **Certificações pagas:** nenhuma por enquanto

---

## Referências do Plano

Os roteiros comparados repetem a mesma ordem: escolher um processo real, mapear, automatizar sem IA, pôr IA em um passo, testar as falhas e manter aprovação humana. Por isso o projeto começa na semana 1, e não depois dos cursos.

- Roteiros: [Barcelona Code School](https://dev.to/bcncodeschool/how-to-become-an-ai-automation-engineer-56g0), [Scaler](https://www.scaler.com/blog/ai-automation-roadmap/) (os dois vendem curso) e [KDnuggets](https://www.kdnuggets.com/automations-with-n8n-a-self-study-roadmap)
- Relato de quem trabalha com isso: na [comunidade do n8n](https://community.n8n.io/t/how-do-you-get-good-at-n8n-when-every-client-uses-different-tools/321893), o conselho é dominar API e tratamento de falhas, não decorar ferramenta
- Operações com IA: a [Rework](https://resources.rework.com/insights/ai-workforce-transformation/first-ai-ops-manager-hire-100-person-company) descreve um papel de processo, treinamento e medição; daí o guia e a explicação da fase 4
