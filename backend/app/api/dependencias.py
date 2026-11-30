from typing import Annotated

from fastapi import Depends, Request
from pymongo.asynchronous.database import AsyncDatabase


def obter_banco(request: Request) -> AsyncDatabase:
    # O cliente e o banco são criados no ciclo de vida da API (app/main.py).
    return request.app.state.banco


BancoDep = Annotated[AsyncDatabase, Depends(obter_banco)]
