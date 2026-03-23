import lmstudio as lms
from fastapi import FastAPI,Body

app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hola, este es un demo de LMStudio con FastAPI"}

@app.post("/analizar")
def analizar(payload: dict = Body(...)):
    texto = payload.get("dato")
    model = lms.llm("llama-2-7b-chat")
    result = model.respond("Analiza el siguiente texto y dime si es positivo, negativo o neutral la respuesta debe ser sola la palabra: "+texto)
    return {"result":str(result)}

#texto = input("Escribe algo: ")
#model = lms.llm("llama-2-7b-chat")
#result = model.respond("Analiza el siguiente texto y dime si es positivo, negativo o neutral la respuesta debe ser sola la palabra: "+texto)
#result2 = model.respond("¿cuantos colores existen en el mundo? responde en español")
#print(result)
#print(result2)
