from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Para rodar a API, use o comando: uvicorn main:app --reload
# chamar a API localmente: http://127.0.0.1:8000/
# chamar o docs da API: http://127.0.0.1:8000/

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # qualquer origem
    allow_credentials=True,
    allow_methods=["*"],   # GET, POST, PUT, DELETE etc
    allow_headers=["*"],   # qualquer header
)

@app.get("/")
def home():
    return {"msg": "API funcionando"}