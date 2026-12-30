# Fundamentos

Anotações sobre os fundamentos de computação base para desenvolvedor.

## Como a web funciona

A internet funciona com base no protocolo **HTTP**, ele é um protocolo de comunicação que permite a obtenção de recursos, como documentos HTML.

é a base de qualquer troca de dados na Web, é um protocolo *cliente-servidor*, que significa que as requisições sao iniciadas pelo destinatário. geralmente um navegador na web

Clientes e servidores se comunicam trocando mensagens individuais (ao contrario de um fluxo de dados). As mensagens enviadas pelo cliente sao chamadas de **requests** e as mensagens enviadas pelo servidor sao chamadas de **responses**

O protocolo HTTP atua na camada de aplicação e é enviado sobre o protocolo TCP, ou em uma conexão TCP criptografada com TLS.

### Componentes de sistemas baseados em HTTP

Sendo um protocolo cliente-servidor, as requests sao enviadas por uma entidades,  o agente-usuário (ou um *proxy* em nome dele). A maior parte do tempo o agente-usuário é um navegador da web

Cada request individual é enviada para um servidor, que ira lidar com isso e fornecer um resultado, chamado de response. No meio dessa comunicação existem varias entidades, chamadas de proxies, que executam operações diferentes e atuam como *gateways* ou caches.

Entre o navegador e o servidor existem muito mais computadores, como roteadores, modems e muito mais. Graças ao modelo de camada na web, essas funcionalidades estão escondidas nas camadas de rede e transporte, respectivamente.

#### Cliente: o agente-usuário

É qualquer ferramenta que age em nome do usuário. Normalmente realizada pelo navegador Web; algumas poucas exceções sao programas usados por engenheiros e desenvolvedores Web.

O navegador **sempre** é a entidade que inicia as requests.

Para montar uma pagina web, o navegador envia uma request para buscar o documento HTML da pagina e posteriormente faz requests ligados a esse arquivo

Uma pagina Web é um documento HTML. Isso significa que algumas partes do texto mostrado sao link, os quais podem ser ativados, para buscar uma nova pagina, permitindo ao usuário redirecionar o seu agente-usuário e navegar pela internet.

#### O servidor de paginas Web

Do outro lado do canal de comunicação esta o servidor que serve o documento requisitado pelo usuário. Se apresenta virtualmente apenas como uma máquina. Pode ser uma rede de servidor, ou um programa complexo que acessa outros servidores.
