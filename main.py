import logging

from fastapi import FastAPI, HTTPException, Path, Query, Request, Response
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError

from database import executar_sql

app = FastAPI(title="API pets")


@app.exception_handler(MySQLError)
def erro_de_banco(request: Request, exc: MySQLError):
    logging.getLogger("uvicorn.error").error("Erro no MySQL: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível acessar o banco de dados."},
    )

def representar_pet(pet):
    return {
        "id": pet["id"],
        "nome": pet["nome"],
        "especie": pet["especie"],
        "tutorId": pet["tutorId"]
    }

def representar_tutores(pet):
    return {
        "id": pet["id"],
        "nome": pet["nome"],
        "especie": pet["especie"],
        "tutorId": pet["tutorId"]
    }


# Rotas

@app.get("/pets")
def listar_pets():
    sql = "SELECT id, nome, especies, tutorId FROM pets ORDER BY id"
    pets = executar_sql(sql)

    return {
        "dados": [ representar_pet(pet) for pet in pets ]
    }

@app.get("/pets")
def listar_tutores():
    sql = "SELECT id, nome, especies, tutorId FROM pets ORDER BY id"
    pets = executar_sql(sql)

    return {
        "dados": [ representar_pet(pet) for pet in pets ]
    }

