from fastapi import FastAPI

app = FastAPI(title="API Clínica Odontológica")

@app.get("/")
def read_root():
    return {"mensaje": "¡El motor de la clínica está en línea!"}