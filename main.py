from fastapi import FastAPI
app = FastAPI()
@app.get("/") #ENDPOINT ,ingresar al primero recurso
def read_root():
    return {"Message": "Hello World. Te saludo desde FastApi"}
@app.get ("/items/{item_id}") #ENDPOINT ,ingresar al segundo recurso
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}