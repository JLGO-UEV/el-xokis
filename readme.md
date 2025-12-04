
# 🚢 EL XOKIS: TITANIC SURVIVAL CAM 📸

> **"Escúchame una cosa, ¿te crees muy listo? A ver si sobrevives al iceberg o te vas directo AL POZO."**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20App-red?style=for-the-badge&logo=flask)
![Cohere](https://img.shields.io/badge/AI-Cohere%20V2-purple?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-EN%20TU%20PRIME-green?style=for-the-badge)

## 🧐 ¿QUÉ ES ESTO?

Bienvenido a la experiencia definitiva de supervivencia histórica basada en **Inteligencia Artificial** y **Faltas de Respeto**.

Esta aplicación web no es un simple predictor. Es un **simulador de juicio** donde "El Xokis" (una IA con la personalidad del streamer más ruidoso de España) analiza tu cara en tiempo real y decide si, en 1912, hubieras sido un héroe o comida para peces.

### 🚀 ¿Cómo funciona la magia?

1.  **Chatbot Hostil**: Hablas con el bot. Si te pones chulo, te pide que enchufes la cámara.
2.  **Computer Vision (Cohere)**: Capturamos tu foto (¡sin guardarla en disco, todo en RAM, optimización G0D!) y una IA multimodal analiza tus rasgos: **Edad, Sexo y Clase Social** (sí, juzga tu apariencia).
3.  **Machine Learning (Random Forest)**: Esos datos pasan por un modelo matemático entrenado con el dataset real del Titanic (`model.pkl`).
4.  **Generación de Insultos (LLM)**: Dependiendo de si vives o mueres, "El Xokis" genera un comentario único, humillante o glorificador, sobre tu destino.

---

## 🛠️ STACK TECNOLÓGICO (Solo para gente con Skill)

*   **Backend**: Flask (Python). Ligero, rápido, sin tonterías.
*   **Frontend**: HTML5, CSS3 (Efecto Neón Twitch), JavaScript (Webcam API & Canvas).
*   **IA Vision & Chat**: [Cohere API](https://cohere.com/) (`command-r-plus` & `command-r-vision`).
*   **Data Science**: Scikit-learn (para el modelo predictivo de supervivencia).

---

## 🎮 CÓMO USAR LA APP (Tutorial para NPCs)

1.  **Abre la web**: Verás un chat oscuro estilo Twitch.
2.  **Habla con El Xokis**: Dile "hola", "quiero jugar" o "dime mi futuro".
    *   *Nota*: Él te responderá con agresividad pasiva. Es parte del encanto.
3.  **Enchufa la Cam**: Cuando el bot te lo pida, se abrirá el overlay de la cámara.
    *   *Tip*: Péinate un poco, que te está viendo una IA.
4.  **📸 FOTÓN**: Dale al botón.
    *   Verás una animación de carga épica (el Xokas girando).
    *   La app procesa tu cara en segundos.
5.  **El Veredicto**:
    *   **Si sobrevives**: Eres un GIGACHAD, un PADRE. Inmortal.
    *   **Si mueres**: Te vas al POZO. F en el chat.

---

## 💻 INSTALACIÓN Y EJECUCIÓN

¿Quieres correr esto en tu máquina? Pues deja de procrastinar y sigue los pasos. Si fallas, es **skill issue**.

### 1. Clona el repositorio
```bash
git clone https://github.com/tu-usuario/el-xokis-titanic.git
cd el-xokis-titanic
```

### 2. Prepara el entorno (No seas gorrinillo, usa un entorno virtual como venv)
```bash
# En Windows
python -m venv venv
.\venv\Scripts\activate

# En Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instala las dependencias
```bash
pip install -r requirements.txt
```

### 4. Configura tu API Key
Necesitas una API Key de **Cohere**. Es gratis para empezar. No seas rata.
Abre `app.py` y busca esta línea (o mejor, usa variables de entorno, pero sé que lo harás así):

```python
co = cohere.ClientV2(api_key="TU_CLAVE_AQUI_PEGA_LA_TUYA")
```

### 5. ¡DALE CAÑA!

Si trabajas en local, ejecuta:

```bash
python app.py
```
Verás algo como `Running on http://127.0.0.1:5000`. Abre eso en tu navegador.

---

## 🧠 ESTRUCTURA DEL PROYECTO

```text
📂 el-xokis-titanic/
│
├── 📂 static/           # Aquí no se guarda NADA, porque somos limpios.
├── 📂 templates/
│   ├── index.html       # El Chat y la Cámara (Overlay JS)
│   └── result.html      # La carta de sentencia final
│
├── app.py               # El cerebro. Flask + Lógica Cohere
├── model.pkl            # El modelo de Random Forest (Titanic Trained)
├── requirements.txt     # Lo que necesitas instalar
└── README.md            # Lo que estás leyendo ahora, crack.
```

---

## 🌟 CARACTERÍSTICAS DESTACADAS

*   **Zero-Disk-Storage**: La imagen viaja en Base64 de tu navegador a la RAM del servidor y vuelve al navegador. **Privacidad máxima**. No guardamos tu cara de lunes por la mañana.
*   **Responsive**: Funciona en tu móvil mientras estás en el baño o en tu PC gaming de 3000€.
*   **Humor Generativo**: Gracias a Cohere, los insultos nunca son iguales. Infinita rejugabilidad.

---

## ⚠️ DISCLAIMER

Este proyecto es una parodia. El modelo de predicción del Titanic tiene una precisión del ~80% (basado en datos históricos reales), pero la parte de adivinar tu clase social por tu cara es pura alucinación de la IA.

**No te ofendas si la IA te llama "Clase 3" o te manda al pozo.** Es humor. Ríete un poco.

---

<div align="center">

**Hecho con 💜 y un poco de mala leche.**
*¿Te ha gustado? Dale una estrella al repo o te baneo.*

</div>