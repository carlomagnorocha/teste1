from fastapi import FastAPI


# Para rodar a API, use o comando: uvicorn main:app --reload
# chamar a API localmente: http://127.0.0.1:8000/
# chamar o docs da API: http://127.0.0.1:8000/

app = FastAPI()

@app.get("/")
def home():
    return {"msg": "API funcionando"}