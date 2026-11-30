from fastapi.testclient import TestClient
from pymongo.errors import ServerSelectionTimeoutError

from app.api.dependencias import obter_banco
from app.main import app


class BancoIndisponivel:
    """Simula um banco que não responde."""

    async def command(self, *args, **kwargs):
        raise ServerSelectionTimeoutError("conexão recusada")


def test_api_usa_o_banco_de_testes(cliente: TestClient, banco_de_testes: str) -> None:
    assert app.state.banco.name == banco_de_testes


def test_saude_retorna_ok_com_banco_disponivel(cliente: TestClient) -> None:
    resposta = cliente.get("/api/v1/saude")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}


def test_saude_retorna_503_com_banco_indisponivel(cliente: TestClient) -> None:
    app.dependency_overrides[obter_banco] = lambda: BancoIndisponivel()

    resposta = cliente.get("/api/v1/saude")

    assert resposta.status_code == 503
    assert resposta.json() == {"detail": "Banco de dados indisponível"}
