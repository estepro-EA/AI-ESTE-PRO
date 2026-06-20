from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "¡Hola! Mi IA está en línea."

@app.route('/ia', methods=['POST'])
def chat():
    # Aquí iría la lógica para conectar con OpenAI u otro modelo
    return jsonify({"respuesta": "Esta es una respuesta simulada de la IA"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
