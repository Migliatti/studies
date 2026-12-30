# Roadmap de Estudos: Automação com IA em 12 Degraus

Meu caderno público de estudo: exercícios, código e registro do que estou aprendendo.

> **Destino:** uma vaga de entrada em automação com IA. No fim da escada, um serviço pequeno vendido a alguém.
>
> **Como funciona:** é um projeto só, que cresce. Cada degrau melhora o programa do anterior e usa o que ele ensinou. Começo do zero, com cerca de 6h por semana e custo obrigatório zero. O README é um norte: os degraus e o "Subo quando" ficam; o caminho entre eles muda conforme a sessão, em arquivo ou em conversa.

O projeto é um **classificador de pedidos**: ele lê o que as pessoas pedem e diz o que é urgente.

**Degrau atual:** 4 — Organizar. O degrau 1 ficou pronto em 28/12/2026; o 2 e o 3, em 30/12/2026.

## A Escada

| | Degrau | O que sai dele |
| :--- | :--- | :--- |
| | **Python** | |
| 1 | Primeiro programa | Um pedido aparece na tela |
| 2 | Decidir | O programa diz se o pedido é urgente |
| 3 | Repetir | Ele faz isso com 10 pedidos |
| 4 | Organizar | O mesmo programa, em partes com nome |
| 5 | Guardar | Ele lê uma planilha e salva o resultado em outra |
| 6 | Conversar com outro sistema | Os pedidos chegam à minha triagem no n8n |
| | **Primeiro teste real** | |
| 7 | Alguém usa | Uma pessoa usa o projeto por uma semana |
| | **SQL** | |
| 8 | Perguntar ao banco | Cinco perguntas respondidas |
| 9 | Gravar no banco | Os pedidos ficam salvos pelo Python |
| | **n8n com IA** | |
| 10 | Automatizar | O fluxo roda sozinho e avisa quando quebra |
| 11 | Pôr IA e medir | Descubro se a IA ganha da minha regra do degrau 2 |
| | **Venda** | |
| 12 | Cobrar por uma entrega | Um preço dito e uma resposta |

**Por que esta ordem:** Python ensina a pensar em passos, SQL guarda e pergunta, o n8n liga as partes, e a IA entra por último porque só dá para saber se ela ajuda comparando com algo mais simples.

## Regras da Escada

1. **Para subir:** o "Subo quando" do degrau, e, em todo degrau, explico o programa sem olhar e mudo uma regra dele sem IA. Se o "Subo quando" já pedir uma dessas provas, ela conta uma vez só. Vale em qualquer modo de estudo.
2. **O primeiro rascunho é meu.** A IA revisa, explica erros e sugere casos que faltaram. Nada entra aqui se eu não souber explicar.
3. **Todo degrau termina no GitHub**, com três linhas: o que faz, como rodar e o que aprendi.
4. **Data é alerta, não prazo.** Se passar da data, corto escopo ou peço ajuda. Não pulo degrau.
5. **Só dados inventados neste repositório.** Dado real de alguém fica fora dele.
6. **O degrau fica pronto** quando o programa funciona, o "Subo quando" está cumprido e as duas provas da regra 1 foram feitas. As caixas são roteiro: não precisam estar todas marcadas.

| Alerta | Onde eu esperava estar |
| :--- | :--- |
| 14/02 | Degrau 6 pronto |
| 21/02 | Degrau 7 pronto |
| 07/03 | Degrau 9 pronto |
| 28/03 | Degrau 11 pronto |
| 11/04 | Degrau 12 pronto |

As datas são estimativa e contam a partir de 04/01/2027.

## Material dos Degraus 1 a 6

- **Base:** exercícios da sessão, em arquivo (`exercicios/degrau-NN/`) ou em conversa, buscados em fonte oficial ou confiável antes de cada sessão. O arquivo traz o enunciado e o link da fonte no topo.
- **Reserva:** [Python do Coddy](https://coddy.tech/landing/pt/python), [Python Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/), do Curso em Vídeo, e [Automate the Boring Stuff](https://automatetheboringstuff.com/3e), em inglês. Entram só quando o exercício da sessão não bastar.

Uso uma base por vez. Trocar de curso no meio parece progresso e não é.

Os exercícios que já estão em `exercicios/` foram feitos antes da convenção atual de nome, enunciado e fonte. Eles continuam como registro do trabalho anterior; os próximos seguem o formato acima.

---

## Em Paralelo aos Degraus 1 a 6: Conversar

Antes de construir para alguém, entender o problema de alguém. Sem oferecer solução.

- [ ] Conversar com 3 pessoas sobre uma tarefa repetitiva e chata que elas fazem
- [ ] Em cada conversa, perguntar: como foi a última vez, quanto tempo levou, o que deu errado
- [ ] Escolher o problema que **mais dói**, e não o mais divertido de programar

---

## Degrau 1: Primeiro Programa

**Pergunta:** o que é um programa?

- [x] Instalar o [Python](https://www.python.org/downloads/) e rodar um arquivo pelo terminal
- [x] Estudar variável, texto, número e `input` (exercícios da sessão)
- [x] **Programa:** pergunta o nome e o pedido de alguém e mostra os dois em uma frase
- [x] Salvar no GitHub

**Subo quando:** [x] explico a diferença entre o texto `"5"` e o número `5`.

**Provas gerais da regra 1:**

- [x] Explicar o programa sem olhar
- [x] Mudar um comportamento do programa sem IA

## Degrau 2: Decidir

**Pergunta:** como o programa escolhe?

- [x] Estudar comparação, `if`, `elif` e `else` (exercícios da sessão)
- [x] Escrever em português a minha regra: o que faz um pedido ser urgente?
- [x] **Programa:** recebe um pedido e responde "urgente" ou "normal"
- [x] Achar um pedido que engana a regra e anotar

**Subo quando:** [x] digo, antes de rodar, o que o programa vai responder para três pedidos.

> Guardar esta regra. No degrau 11 ela é a adversária da IA.

## Degrau 3: Repetir

**Pergunta:** como ele faz a mesma coisa muitas vezes?

- [x] Estudar lista e `for` (exercícios da sessão)
- [x] **Programa:** classifica 10 pedidos de uma lista e conta quantos são urgentes

**Subo quando:** [x] acrescento o 11º pedido sem mexer no resto do código.

## Degrau 4: Organizar

**Pergunta:** como eu acho as coisas quando o programa cresce?

- [ ] Estudar função e dicionário (exercícios da sessão)
- [ ] **Programa:** o mesmo do degrau 3, com cada pedido em um dicionário (nome, texto, urgência) e a regra dentro de uma função

**Subo quando:** mudo a regra em um lugar só e o programa inteiro obedece.

## Degrau 5: Guardar em Planilha

**Pergunta:** como o resultado sobrevive quando o programa fecha?

- [ ] Estudar arquivo e CSV (exercícios da sessão; [documentação em português](https://docs.python.org/pt-br/3/library/csv.html))
- [ ] **Programa:** lê 20 pedidos inventados de um CSV e salva outro com a coluna "urgência"
- [ ] Testar com uma linha vazia e com um pedido sem nome

**Subo quando:** abro o resultado no programa de planilhas e ele está certo, inclusive nas linhas estranhas.

## Degrau 6: Conversar com Outro Sistema

**Pergunta:** como dois programas trocam informação?

- [ ] Explicar com um desenho: requisição, corpo (*body*), resposta e código de status
- [ ] Rodar o n8n no meu computador com [`npx n8n@2.48.5 start`](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-npm), sem Docker, e importar e publicar nele a [triagem](https://github.com/Migliatti/n8n-support-triage). Versão testada no Mac em 24/12/2026: pedido válido volta 201 e inválido volta 400. A documentação pede Node.js de 20.19 a 24.x
- [ ] Estudar JSON, `requests` e tratamento de erro (exercícios da sessão; [guia do requests](https://requests.readthedocs.io/en/latest/user/quickstart/), em inglês)
- [ ] **Programa:** lê o CSV, envia cada pedido à triagem e salva as respostas
- [ ] Desligar o n8n no meio e fazer o programa avisar em vez de quebrar

**Subo quando:** explico o caminho de um pedido, da planilha até a resposta, e o que acontece se a triagem estiver fora do ar.

## Degrau 7: Alguém Usa

**Pergunta:** isto serve para outra pessoa além de mim?

- [ ] Escolher uma das 3 pessoas e uma tarefa pequena dela
- [ ] **Antes de construir, medir:** quanto tempo a tarefa leva hoje, em pelo menos 3 vezes
- [ ] Adaptar o projeto para essa tarefa. Se precisar de mais de um degrau novo, a tarefa é grande demais
- [ ] Combinar como roda: a pessoa me manda a planilha, eu rodo no meu computador e devolvo. Não precisa de servidor
- [ ] Deixar em uma semana de uso real e anotar o que ela estranhou
- [ ] Medir o tempo de novo

**Subo quando:** tenho o tempo antes, o tempo depois e uma lista do que a pessoa não entendeu. Se ela parou de usar, também subo, desde que eu saiba o motivo.

---

## Degraus 8 a 12, em Uma Linha

Detalho cada um quando chegar perto. O degrau 7 deve mudar alguma coisa aqui.

- [ ] **8. Perguntar ao banco:** consultas com `SELECT`, filtro, agrupamento e `JOIN`. Exercícios da sessão, em fonte confiável (por exemplo [SQLBolt](https://sqlbolt.com/), em inglês). Reserva em português: [Coddy SQL](https://coddy.tech/landing/pt/sql)
- [ ] **9. Gravar no banco:** Python salvando no Postgres com `psycopg`, pelo [guia do Neon](https://neon.com/docs/guides/python), que tem plano grátis. A senha do banco nunca vai para o GitHub
- [ ] **10. Automatizar:** o fluxo roda sozinho e avisa quando quebra. Cursos oficiais do n8n, em inglês: [N8N101](https://learn.n8n.io/courses/course-v1:n8n+N8N101+2026H2/about), [N8N102](https://learn.n8n.io/courses/course-v1:n8n+N8N102+2026H2/about) e [N8N103](https://learn.n8n.io/courses/course-v1:n8n+N8N103+2026H2/about)
- [ ] **11. Pôr IA e medir:** 30 pedidos inventados, com a resposta certa escrita antes. Quem acerta mais, a IA ou a regra do degrau 2? Se a IA falhar, a regra assume; na dúvida, uma pessoa decide. Leitura: [Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [ ] **12. Cobrar por uma entrega:** oferecer uma automação pequena, com preço, e registrar a resposta. Um "não" com motivo também completa o degrau. Antes de emitir nota, falar com um contador

### Onde a automação roda

| Quando | Onde | Atenção |
| :--- | :--- | :--- |
| Degraus 1 a 9 | Meu computador | Custo zero; só funciona com ele ligado |
| Cursos do n8n, no degrau 10 | [Teste grátis do n8n Cloud](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial) | Dura **14 dias**: ativar só no dia de começar os cursos e baixar os fluxos antes do fim |
| Meu projeto, degraus 10 e 11 | n8n no meu computador | Não depende do teste grátis |
| Degrau 12 | A definir com quem contratar | A hospedagem entra no preço, e a conta fica no nome da pessoa |

---

## O Que Ficou de Fora

- **Agentes autônomos, RAG, MCP e Docker:** só depois do degrau 11.
- **Robô de atendimento no WhatsApp:** cobra por mensagem no canal oficial, arrisca bloqueio no não oficial e exige suporte constante.
- **UiPath, Power Automate, Excel e Power BI:** se uma vaga ou uma pessoa pedir.
- **Back-end:** a grade antiga está em [arquivo/backend.md](arquivo/backend.md). SQL, API e Git servem aos dois caminhos.
- **Notas em texto:** parei de escrevê-las; o que aprendo fica no [registro](registro.md) e na [fila de revisão](revisao.md). As antigas estão em [arquivo/notas/](arquivo/notas/).
- **Certificações pagas:** nenhuma por enquanto.

## De Onde Veio Este Plano

Em 24/12/2026 foram lidos 25 anúncios de vagas, 15 de automação e IA e 10 de desenvolvimento. Nos 15 de automação e IA, Python aparece em 11, n8n em 9, APIs em 9 e SQL em 8. Dez aceitam graduação em andamento e seis citam projetos próprios.

A amostra é pequena e quase toda da Grande São Paulo. Serve para escolher uma direção, não para prever contratação. Vale reler uns 15 anúncios a cada três meses e corrigir a rota.
