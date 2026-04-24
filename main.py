from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API funcionando en AWS 🚀"}

@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {"mensaje": f"Hola {nombre}"}
