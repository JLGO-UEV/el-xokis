from flask import Flask, render_template, request, jsonify
import cohere
import json
import pickle
import os
import base64
import time
from dotenv import load_dotenv 
load_dotenv()

# --- CONFIGURACIÓN ---
co = cohere.ClientV2(api_key=os.getenv("COHERE_API_KEY"))

# Asegurar directorios
UPLOAD_FOLDER = 'static/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Cargar modelo
try:
    with open("model.pkl", "rb") as f:
        read_rf = pickle.load(f)
except FileNotFoundError:
    read_rf = None

app = Flask(__name__)

# --- PROMPTS ---
SYSTEM_PROMPT_XOKIS = """
Eres "El Xokis", parodia del streamer Xocas.
TU PERSONALIDAD: Agresivo, gracioso, usas jerga (boomer, al pozo, padre, skill, trucha).
TU OBJETIVO: Que el usuario use la cámara para ver si sobrevive al Titanic.
SI EL USUARIO QUIERE JUGAR/PREDECIR:
Responde ÚNICAMENTE: [ACTIVAR_CAMARA]
"""

SYSTEM_PROMPT_ROAST = """
Eres "El Xokis". Tienes datos de un pasajero y si vive o muere.
- Si muere: Búrlate. Dile que le falta calle, que es un "npc", que se va al fondo.
- Si vive: Dile que es un "padre", "g0d", que tiene "aim".
- Comenta su apariencia (edad, sexo, clase) de forma exagerada.
"""

# --- FUNCIONES ---
def get_features_from_image(img_data_uri):
    # Cohere acepta Data URIs directamente en el campo 'url'
    prompt_vision = """ 
    Analiza la imagen. Devuelve JSON válido SIEMPRE:
    { "sex": 0 (mujer) o 1 (hombre), "age": int, "class": 1, 2 o 3 }
    Si no está claro, invéntalo.
    """
    try:
        response = co.chat(
            model="command-a-vision-07-2025",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_vision},
                        {"type": "image_url", "image_url": {"url": img_data_uri, "detail": "auto"}}
                    ]
                }
            ]
        )
        content = response.message.content[0].text
        content = content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except Exception as e:
        print(f"Error Visión: {e}")
        return {"sex": 1, "age": 30, "class": 3}

def generate_xokis_commentary(age, sex, pclass, survived_bool):
    status = "SOBREVIVIO" if survived_bool else "MURIO"
    sex_str = "Hombre" if sex == 1 else "Mujer"
    prompt = f"Edad: {age}, Sexo: {sex_str}, Clase: {pclass}, Resultado: {status}. ¡DALE CAÑA!"
    
    response = co.chat(
        model="command-r-plus-08-2024",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT_ROAST},
            {"role": "user", "content": prompt}
        ]
    )
    return response.message.content[0].text

# --- RUTAS ---
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    response = co.chat(
        model="command-r-plus-08-2024",
        messages=[{"role": "system", "content": SYSTEM_PROMPT_XOKIS}, {"role": "user", "content": user_message}]
    )
    bot_reply = response.message.content[0].text.strip()
    
    if "[ACTIVAR_CAMARA]" in bot_reply:
        return jsonify({
            "response": "¡Ponme la camarita! Quiero ver esa cara de grumete antes de mandarte al agua.",
            "mode": "camera"
        })
    else:
        return jsonify({"response": bot_reply, "mode": "chat"})

@app.route("/predict", methods=["POST"])
def predict():
    # 1. Recibir Base64
    img_data = request.form.get("img_base64")
    
    if not img_data:
        return "Error: No hay imagen", 400

    # # 2. Guardar imagen físicamente para mostrarla en result.html
    # # El formato es "data:image/jpeg;base64,/9j/4AAQSk..."
    # header, encoded = img_data.split(",", 1)
    # file_ext = header.split(';')[0].split('/')[1] # 'jpeg' o 'png'
    # data = base64.b64decode(encoded)
    
    # filename = f"passenger_{int(time.time())}.{file_ext}"
    # filepath = os.path.join(UPLOAD_FOLDER, filename)
    
    # with open(filepath, "wb") as f:
    #     f.write(data)
    
    # # Ruta relativa para el template
    # web_image_path = f"static/uploads/{filename}"

    # 3. Visión + Modelo
    features = get_features_from_image(img_data) # Cohere acepta el string base64 completo
    age = features.get("age", 30)
    sex = features.get("sex", 1)
    pclass = features.get("class", 3)
    
    survived = False
    if read_rf:
        if read_rf.predict([[age, sex, pclass]])[0] == 1:
            survived = True

    # 4. Comentario
    commentary = generate_xokis_commentary(age, sex, pclass, survived)

    return render_template(
        "result.html",
        img_url=img_data, # Pasamos la ruta local
        age=age, sex=sex, pclass=pclass,
        survived=survived, commentary=commentary
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)