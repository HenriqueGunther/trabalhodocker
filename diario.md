# Diário de Desenvolvimento

## Desenvolvimento inicial

O projeto foi desenvolvido utilizando Python com Flask para criação da API
e Redis como serviço auxiliar para armazenamento de informações temporárias.

A aplicação foi organizada para funcionar utilizando containers Docker,
permitindo que a aplicação e o Redis executem de forma independente.


## Problema 1 - Comunicação entre aplicação e Redis

### Problema encontrado

Durante os primeiros testes, a aplicação não acessava o Redis
corretamente quando executada em containers separados.

### Erro encontrado

A aplicação tentava acessar o Redis utilizando localhost, porém dentro
do Docker cada serviço possui seu próprio ambiente.

### Solução aplicada

Neste caso, com ajuda da IA para solucionar, foi criada uma variável de ambiente chamada REDIS_HOST no arquivo docker-compose.yml.

A aplicação passou a obter esse valor utilizando:

os.getenv("REDIS_HOST", "localhost")

Assim, o serviço Flask consegue encontrar o container Redis através do
nome definido no Docker Compose.


## Problema 2 - Organização do Dockerfile

### Problema encontrado

Inicialmente o Dockerfile copiava todos os arquivos antes da instalação
das dependências.

### Solução aplicada

O Dockerfile foi alterado para copiar primeiro o arquivo requirements.txt
e instalar as dependências antes de copiar o restante do código.

Essa alteração permite que o Docker utilize o cache das dependências,
reduzindo o tempo de criação da imagem quando apenas o código é alterado.


## Problema 3 - Acesso externo ao Flask

### Problema encontrado

A aplicação Flask funcionava internamente, mas não era acessível fora
do container.

### Solução aplicada

Foi configurado o Flask utilizando:

host="0.0.0.0"

permitindo que a aplicação aceite conexões externas através da porta
exposta pelo Docker.


## Resultado final

Após as correções, a aplicação passou a funcionar utilizando dois serviços:

- Container Flask responsável pela API
- Container Redis responsável pelo armazenamento temporário

Os serviços conseguem se comunicar através da rede criada pelo Docker Compose.