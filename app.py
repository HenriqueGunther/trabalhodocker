from flask import Flask, request
import redis
import os

app = Flask(__name__)

# Obtém o endereço do Redis a partir da variável de ambiente definida no docker-compose.yml.

redis_host = os.getenv("REDIS_HOST", "localhost")

# Cria a conexão com o Redis.
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)


@app.route("/")
def home():
    # Incrementa um contador de acessos armazenado no Redis.
    acessos = r.incr("acessos")

    return f"""
    <h1>Smart Parking</h1>
    <p>Acesse /vagas?ocupadas=5</p>
    <p>Total de acessos registrados no Redis: {acessos}</p>
    """


# A rota recebe um parâmetro pela URL e calcula as vagas livres.
# Foi utilizada uma constante para facilitar futuras alterações sem modificar a lógica da aplicação.

@app.route("/vagas")
def vagas():
    total_vagas = 20

    ocupadas = int(request.args.get("ocupadas", 0))
    livres = total_vagas - ocupadas

    return {
        "total_vagas": total_vagas,
        "ocupadas": ocupadas,
        "livres": livres
    }


if __name__ == "__main__":
    # O host 0.0.0.0 permite que a aplicação seja acessada fora do container Docker.
    
    app.run(host="0.0.0.0", port=5000)