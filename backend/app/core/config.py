from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracoes(BaseSettings):
    """Configurações da aplicação, lidas de variáveis de ambiente ou do arquivo .env."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    nome_app: str = "Catálogo de Filmes"

    # A URL inclui usuário e senha, por isso é SecretStr: não aparece em logs nem em repr().
    mongodb_url: SecretStr = SecretStr(
        "mongodb://catalogo:catalogo@localhost:27018/?authSource=admin"
    )
    mongodb_banco: str = "catalogo"
    # Banco apagado e recriado pelos testes automatizados; precisa ser diferente de mongodb_banco.
    mongodb_banco_testes: str = "catalogo_test"


@lru_cache
def obter_configuracoes() -> Configuracoes:
    return Configuracoes()
