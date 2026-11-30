from fastapi import APIRouter, HTTPException, status
from pymongo.errors import PyMongoError

from app.api.dependencias import BancoDep

router = APIRouter(tags=["Saúde"])


@router.get("/saude", summary="Verifica se a API e o banco estão disponíveis")
async def verificar_saude(banco: BancoDep) -> dict[str, str]:
    try:
        await banco.command("ping")
    except PyMongoError as erro:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Banco de dados indisponível",
        ) from erro
    return {"status": "ok"}
