import lmstudio as lms
from fastapi import FastAPI,Body
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

#este es el puente que permite que la aplicación frontend pueda comunicarse con esta API 
# sin problemas de CORS, lo que es esencial para el correcto funcionamiento de la aplicación
# en diferentes entornos y navegadores.

modelo = lms.llm("mistral-7b-instruct-v0.3")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # permite que cualquier solicitud de cualquier origen pueda acceder a la API
    allow_credentials=True,
    allow_methods=["*"], # permite los metodos HTTP
    allow_headers=["*"] # permite enviar Json y demas encabezados por el boy
)

datosRiesgos = {
    "totalAnalizados": 100,
    "alto": 45,
    "medio": 30,
    "bajo": 75
}




# metodo get para verificar que la API esta activa y dar informacion sobre el proyecto
@app.get("/")
async def root():
    return {"estado de la API": "activo",
            "mensaje": "Bienvenido al detector de fraude. Envíe un mensaje a analizar a través del endpoint /analizar.",
            "modelo": "mistral-7b-instruct-v0.3",
            "proyecto": "Detector Inteligente de Fraude"}

import random

@app.post("/mock")
def generar_datos_mock():
    global datosRiesgos

    # Generar valores individuales primero
    alto = random.randint(10, 100)
    medio = random.randint(10, 100)
    bajo = random.randint(10, 100)

    # Calcular total como suma real
    total = alto + medio + bajo

    datosRiesgos = {
        "totalAnalizados": total,
        "alto": alto,
        "medio": medio,
        "bajo": bajo
    }

    return {
        "mensaje": "Datos generados correctamente",
        "datos": datosRiesgos
    }

@app.post("/reset")
def reset_estadisticas():
    global datosRiesgos

    datosRiesgos = {
        "totalAnalizados": 0,
        "alto": 0,
        "medio": 0,
        "bajo": 0
    }

    return {"mensaje": "Estadísticas reiniciadas correctamente"}


#metodo get para obtener las estadisticas de los mensajes analizados
@app.get("/estadisticas")
async def estadisticas():
    return {"datos": "Estadísticas de análisis de mensajes",
            "totalAnalizados": datosRiesgos["totalAnalizados"],
            "alto": datosRiesgos["alto"],
            "medio": datosRiesgos["medio"],
            "bajo": datosRiesgos["bajo"]}


#se usa la IA para generar un informe detallado sobre las tendencias de fraude detectadas en los mensajes analizados, incluyendo recomendaciones para mejorar la seguridad y reducir el riesgo de fraude en el futuro.
@app.get("/informe")
async def generarInforme():
    try:
        # se asigna los valores correspondiente a cada variable para luego ser utilizada en el prompt que se le enviara al modelo de lenguaje para generar el informe, 
        # se calcula el porcentaje de cada nivel de riesgo en base al total de mensajes analizados para proporcionar una visión más clara de la distribución de riesgos.
        total = datosRiesgos["totalAnalizados"]
        alto = datosRiesgos["alto"]
        medio = datosRiesgos["medio"]
        bajo = datosRiesgos["bajo"]

        if total == 0:
            return {"error": "No se han analizado mensajes aún. Por favor, analice algunos mensajes antes de generar un informe."}
        
        # modelo = lms.llm("mistral-7b-instruct-v0.3")

        prompt = f"""
        Actúa como un Auditor de Ciberseguridad. Analiza este reporte:

        IMPORTANTE: Responde TODO en español (no uses inglés).


        - Total: {total} mensajes.
        - Riesgo Alto: {datosRiesgos['alto']} ({alto:.1f}%)
        - Riesgo Medio: {datosRiesgos['medio']} ({medio:.1f}%)
        - Riesgo Bajo: {datosRiesgos['bajo']} ({bajo:.1f}%)
        
        Redacta un Informe de Reflexión Estratégica. 
        Incluye: Panorama Estadístico, Diagnóstico de Vulnerabilidad, 
        Alerta al Usuario y una Reflexión Humana sobre la cultura digital.
        """

        informe = modelo.respond(prompt)

        return {"informe": str(informe)
    }

    except Exception as e:
        return {"error": str(e)}


# metodo post para analizar el mensaje enviado por el usuario y determinar si es fraudulento o no
@app.post("/analizar")
def analizarFraude(input_data: dict = Body(...)):

    mensaje_usuario = input_data.get("texto", "")
    if len(mensaje_usuario.strip()) < 5:
        return {"error": "El mensaje es demasiado corto para ser analizado. Por favor, envíe un mensaje con al menos 5 caracteres."}
    try:
        # modelo = lms.llm("mistral-7b-instruct-v0.3")
        prompt = f"""
        Actúa como un experto en ciberseguridad. 

        IMPORTANTE: Responde TODO en español (no uses inglés).
        
        Analiza el siguiente mensaje y determina si es fraudulento (spam, phishing, etc.).
        
        Responde estrictamente con este formato:
        - Nivel de riesgo: (alto, medio, bajo)
        - Justificación: (explica por qué el mensaje es considerado fraudulento o no).
        - recomendación: (sugiere acciones a tomar el usuario si el mensaje es fraudulento).
        
        Mensaje a analizar:
        {mensaje_usuario}
        """

        resultado = modelo.respond(prompt)
        nivel_riesgo = str(resultado).lower() # se convierte a minúsculas para facilitar la comparación y normalización del nivel de riesgo

        # aqui normalizo la respuesta del modelo para asegurarme de que el nivel de riesgo se clasifique correctamente, incluso si el modelo responde con variaciones como "riesgo alto", "nivel medio", etc.
        if "alto" in nivel_riesgo:
            nivel_riesgo = "Alto"
        elif "medio" in nivel_riesgo:
            nivel_riesgo = "Medio"
        elif "bajo" in nivel_riesgo:
            nivel_riesgo = "Bajo"

        actualizar_estadisticas(nivel_riesgo.lower())

        return {
        "analisis": str(resultado)}
    except Exception as e:
        return {"error": str(e)}

#funcion para actualizar las estadisticas de los mensajes analizados
def actualizar_estadisticas(nivel_riesgo):
    datosRiesgos["totalAnalizados"] += 1
    if nivel_riesgo == "alto":
        datosRiesgos["alto"] += 1
    elif nivel_riesgo == "medio":
        datosRiesgos["medio"] += 1
    elif nivel_riesgo == "bajo":
        datosRiesgos["bajo"] += 1
