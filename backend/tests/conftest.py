from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure

from app.core.config import obter_configuracoes
from app.db.mongo import TEMPO_SELECAO_SERVIDOR_MS
from app.main import app

COMANDO_INICIAR_MONGO = "docker compose -f infra/docker-compose.yml up -d --wait"


@pytest.fixture(scope="session", autouse=True)
def banco_de_testes() -> Iterator[str]:
    """Faz a API usar o banco de testes, e não o de desenvolvimento, durante toda a sessão."""
    configuracoes = obter_configuracoes()
    nome = configuracoes.mongodb_banco_testes
    if nome == configuracoes.mongodb_banco:
        pytest.exit(
            "MONGODB_BANCO_TESTES deve ser diferente de MONGODB_BANCO, "
            "pois os testes apagam o banco de testes.",
            returncode=1,
        )

    # Variáveis de ambiente têm prioridade sobre o .env; o cache é limpo para relê-las.
    with pytest.MonkeyPatch.context() as ambiente:
        ambiente.setenv("MONGODB_BANCO", nome)
        obter_configuracoes.cache_clear()
        yield nome
    obter_configuracoes.cache_clear()


@pytest.fixture
def banco_limpo(banco_de_testes: str) -> None:
    """Apaga o banco de testes antes do teste, para que um teste não dependa de outro."""
    url = obter_configuracoes().mongodb_url.get_secret_value()
    problema = None
    with MongoClient(url, serverSelectionTimeoutMS=TEMPO_SELECAO_SERVIDOR_MS) as cliente:
        try:
            cliente.drop_database(banco_de_testes)
        except ConnectionFailure:
            problema = (
                "MongoDB indisponível. Inicie-o a partir da raiz do repositório: "
                f"{COMANDO_INICIAR_MONGO}"
            )
        except OperationFailure as erro:
            problema = (
                f"O MongoDB recusou a operação (código {erro.code}). Confira usuário, senha e "
                "porta em MONGODB_URL: outro MongoDB pode estar respondendo nessa porta."
            )
    if problema:
        pytest.fail(problema, pytrace=False)


@pytest.fixture
def cliente(banco_limpo: None) -> Iterator[TestClient]:
    with TestClient(app) as cliente:
        yield cliente
    app.dependency_overrides.clear()
