from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.rotas import api_router
from app.core.config import obter_configuracoes
from app.db.mongo import criar_cliente_mongo


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI) -> AsyncIterator[None]:
    # Um único cliente do MongoDB para toda a API: ele mantém um pool de conexões
    # reaproveitado entre as requisições e é fechado quando a API encerra.
    configuracoes = obter_configuracoes()
    async with criar_cliente_mongo(configuracoes.mongodb_url.get_secret_value()) as cliente:
        app.state.banco = cliente[configuracoes.mongodb_banco]
        yield


app = FastAPI(title=obter_configuracoes().nome_app, version="0.1.0", lifespan=ciclo_de_vida)
app.include_router(api_router)
