# Backend

API REST do Catálogo de Filmes. Por enquanto há a estrutura da aplicação, a conexão com o MongoDB e a verificação de saúde. Autenticação, integração com o TMDb, lista pessoal, comentários e recomendações ainda não foram implementados.

## Tecnologias

- Python 3.14 com FastAPI
- MongoDB com o PyMongo (API assíncrona, `AsyncMongoClient`)
- pydantic-settings para a configuração
- uv, pytest e Ruff

## Organização

| Pasta | Conteúdo |
| --- | --- |
| [app/api/](app/api/) | Rotas REST (prefixo `/api/v1`) e dependências do FastAPI. |
| [app/core/](app/core/) | Configuração lida do ambiente ou do `.env`. |
| [app/db/](app/db/) | Criação do cliente do MongoDB. |
| [tests/](tests/) | Testes automatizados. |

A API cria um único cliente do MongoDB ao iniciar ([main.py](app/main.py)) e o fecha ao encerrar. A conexão só é aberta na primeira operação, então a API inicia mesmo com o banco fora do ar. Nesse caso, as operações falham depois de 5 segundos.

## Configuração

Pré-requisitos: [uv](https://docs.astral.sh/uv/) e o MongoDB em execução. Para iniciar o banco local, consulte [infra/](../infra/README.md). O uv instala o Python 3.14 se ele ainda não estiver disponível.

Os valores padrão já apontam para o MongoDB de `infra/`, então o `.env` só é necessário para alterá-los. Na pasta `backend/`, copie o arquivo de exemplo e edite o `.env`, que não é versionado:

```bash
cp .env.example .env
```

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `MONGODB_URL` | `mongodb://catalogo:catalogo@localhost:27018/?authSource=admin` | Conexão com o MongoDB. |
| `MONGODB_BANCO` | `catalogo` | Banco da aplicação. |
| `MONGODB_BANCO_TESTES` | `catalogo_test` | Banco dos testes, apagado antes de cada teste. Precisa ser diferente de `MONGODB_BANCO`. |

## Execução

Na pasta `backend/`:

```bash
uv sync
uv run fastapi dev app/main.py
```

A API fica em `http://localhost:8000`, e a documentação interativa (Swagger), em `http://localhost:8000/docs`.

## Endpoints

Todas as rotas usam o prefixo `/api/v1`.

| Método | Rota | Autenticação | Descrição |
| --- | --- | --- | --- |
| `GET` | `/saude` | — | Estado da API e do banco. Retorna `{"status": "ok"}` ou, com o banco indisponível, `503` com `{"detail": "Banco de dados indisponível"}`. |

## Testes e qualidade

Os testes usam o MongoDB real, no banco definido em `MONGODB_BANCO_TESTES`, e não alteram o banco da aplicação. Com o MongoDB em execução, na pasta `backend/`:

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

Se o MongoDB não estiver acessível ou recusar a autenticação, os testes param com uma mensagem indicando a causa.
