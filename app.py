from flask import Flask
import os

app = Flask(__name__)

@app.get("/")
def home():
    return {"status": "online", "mensagem": "API de Monitoramento DevOps rodando com sucesso!"}

if __name__ == "__main__":
    # O host 0.0.0.0 é fundamental para o Docker funcionar
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)