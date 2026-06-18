# Smart Parking - Aplicação Docker


## Descrição

O projeto consiste em uma aplicação simples de gerenciamento de vagas
de estacionamento desenvolvida utilizando Flask.

A aplicação permite consultar a quantidade de vagas disponíveis e utiliza
Redis como serviço auxiliar para armazenamento de informações temporárias.


## Tecnologias utilizadas

- Python
- Flask
- Redis
- Docker
- Docker Compose


## Arquitetura da aplicação

O projeto possui dois serviços executados através do Docker Compose:


### App Flask

Responsável pela execução da API e processamento das requisições.


### Redis

Utilizado como armazenamento temporário para registrar informações
como contador de acessos.


A comunicação entre os serviços ocorre através da rede interna criada
automaticamente pelo Docker Compose.


## Como executar


Construir as imagens:

docker compose build


Iniciar os containers:

docker compose up


Após iniciar, a aplicação estará disponível em:

http://localhost:5000


## Rotas disponíveis


### Página inicial

GET /

Exibe informações da aplicação e contador de acessos armazenado no Redis.


### Consulta de vagas

GET /vagas?ocupadas=5


Exemplo de retorno:

{
    "total_vagas":20,
    "ocupadas":5,
    "livres":15
}


## Dockerfile

A imagem utilizada como base é Python 3.12 slim.

A escolha da imagem slim foi feita para reduzir o tamanho final da imagem,
mantendo compatibilidade com a aplicação Flask.

O Dockerfile também utiliza o cache de dependências copiando primeiro
o requirements.txt antes do restante do código.


## Docker Compose

O Docker Compose configura dois serviços:

- app: aplicação Flask
- redis: serviço de armazenamento em memória utilizado pela aplicação


Foi configurada uma variável de ambiente REDIS_HOST para que a aplicação
encontre o serviço Redis através da rede interna Docker.


## Uso de IA

Foi utilizado ChatGPT como ferramenta de apoio durante o desenvolvimento.

A ferramenta auxiliou na compreensão dos conceitos de Docker,
Docker Compose, Redis e organização dos arquivos do projeto.

As decisões finais foram analisadas e ajustadas durante o desenvolvimento,
buscando compreender o funcionamento de cada parte.

# Integrantes: Henrique Gunther (1135955); Vitor Hugo Milani (1136221)