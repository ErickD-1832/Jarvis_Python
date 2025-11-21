from flask import Flask, render_template, request, jsonify
from Jarvis import Jarvis

app = Flask(__name__)

jarvis = Jarvis()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    mensaje = data.get("mensaje")
    respuesta = jarvis.responder(mensaje)
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(debug=True)
    
    
#     Explicación:

# Flask crea un servidor web ligero. render_template sirve archivos HTML desde templates/.

# jarvis = Jarvis() crea la instancia del chatbot en memoria cuando se inicia el servidor.

# @app.route("/") define la ruta raíz que carga tu index.html.

# @app.route("/send", methods=["POST"]) define una ruta que recibe mensajes (peticiones POST con JSON) desde el frontend y responde con JSON (jsonify).