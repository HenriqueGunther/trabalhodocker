# A versão slim reduz o tamanho da imagem mantendo compatibilidade com Flask.
FROM python:3.12-slim

# Define a pasta padrão dentro do container onde a aplicação será executada.
WORKDIR /app

# Copia primeiro apenas as dependências.
# Isso permite que o Docker reutilize o cache caso o código mude, evitando reinstalar bibliotecas desnecessariamente.

COPY requirements.txt .

# Instala as bibliotecas necessárias para executar a aplicação.
# O --no-cache-dir evita guardar arquivos temporários e reduz o tamanho da imagem.
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o código restante da aplicação para dentro do container.
COPY . .

# Documenta a porta utilizada pela aplicação Flask.
EXPOSE 5000

# Comando executado automaticamente quando o container inicia.
CMD ["python", "app.py"]