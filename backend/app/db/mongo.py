from pymongo import AsyncMongoClient

# Tempo máximo para encontrar o servidor antes de falhar. O padrão do driver é de 30 s,
# longo demais para a verificação de saúde e para as requisições da API.
TEMPO_SELECAO_SERVIDOR_MS = 5000


def criar_cliente_mongo(url: str) -> AsyncMongoClient:
    """Cria o cliente do MongoDB. A conexão só é aberta na primeira operação."""
    # tz_aware: as datas lidas do banco voltam com fuso horário (UTC).
    return AsyncMongoClient(url, serverSelectionTimeoutMS=TEMPO_SELECAO_SERVIDOR_MS, tz_aware=True)
