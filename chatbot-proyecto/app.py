from flask import Flask, request, jsonify, render_template, json
import difflib  # Para buscar coincidencias aproximadas

app = Flask(__name__, static_folder="static")  # Asegurar la carpeta de archivos estáticos

# Cargar respuestas desde el archivo JSON
with open("respuestas.json", "r", encoding="utf-8") as file:
    respuestas = json.load(file)  # Cargamos el archivo respuestas.json

@app.route("/")
def home():
    return render_template("index.html")  # Renderiza la página HTML con conexión al CSS

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json  # Recibir el mensaje del usuario en formato JSON
    mensaje = data.get("mensaje", "").lower()  # Convertir a minúsculas para evitar errores
    
    # Buscar respuesta exacta
    if mensaje in respuestas:
        respuesta = respuestas[mensaje]
    else:
        # Buscar coincidencias cercanas
        coincidencias = difflib.get_close_matches(mensaje, respuestas.keys(), n=1, cutoff=0.5)
        if coincidencias:
            respuesta = respuestas[coincidencias[0]]
        else:
            respuesta = "Lo siento, no entiendo la pregunta. ¿Puedes reformularla?"

    # Devolver respuesta en formato JSON
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(debug=True)
