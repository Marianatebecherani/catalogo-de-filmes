# Infra

Configurações para executar os serviços da aplicação em ambiente local.

## Pré-requisitos

- Docker com Docker Compose v2.

## Serviços

| Serviço | Imagem | Porta padrão | Descrição |
| --- | --- | --- | --- |
| `mongodb` | `mongo:8.0` | 27018 | Banco da aplicação (`catalogo`) e banco de testes (`catalogo_test`). |

A porta padrão no computador é 27018, e não a 27017 convencional, porque a 27017 costuma estar ocupada por um MongoDB instalado no próprio sistema (por exemplo, como serviço do Windows). Nesse caso, o Docker publica a porta sem erro, mas as conexões em `localhost:27017` chegam ao MongoDB do sistema, e o sintoma é uma falha de autenticação. Dentro do container, o MongoDB continua na 27017.

O MongoDB cria cada banco na primeira gravação, então não há script de inicialização. A autenticação está ativada com um usuário administrador (`root`), criado na primeira inicialização do volume. Ele serve apenas ao ambiente local e se autentica no banco `admin`, o que exige `authSource=admin` na URL de conexão:

```text
mongodb://catalogo:catalogo@localhost:27018/?authSource=admin
```

Os dados ficam nos volumes `catalogo-de-filmes_mongodb_dados` e `catalogo-de-filmes_mongodb_config`.

## Configuração

Os valores padrão (usuário, senha e porta) estão no [docker-compose.yml](docker-compose.yml). Para alterá-los, copie o arquivo de exemplo e edite o `.env`, que não é versionado:

```bash
cp infra/.env.example infra/.env
```

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `MONGO_USUARIO` | `catalogo` | Usuário administrador. |
| `MONGO_SENHA` | `catalogo` | Senha do administrador. |
| `MONGO_PORTA` | `27018` | Porta publicada no computador. |

Usuário e senha só são aplicados quando o volume é criado. Para trocá-los depois, recrie o volume (o que apaga os dados) ou altere o usuário pelo `mongosh`. Se a porta 27018 também estiver em uso, defina outra em `MONGO_PORTA` e ajuste a URL de conexão do backend.

## Comandos

Execute a partir da raiz do repositório:

```bash
# Iniciar o banco e aguardar até ficar saudável
docker compose -f infra/docker-compose.yml up -d --wait

# Ver o estado e os logs
docker compose -f infra/docker-compose.yml ps
docker compose -f infra/docker-compose.yml logs -f mongodb

# Abrir o mongosh dentro do container
docker compose -f infra/docker-compose.yml exec mongodb mongosh -u catalogo -p catalogo --authenticationDatabase admin

# Parar o banco, preservando os dados
docker compose -f infra/docker-compose.yml down
```

Para apagar todos os dados e recriar os bancos do zero, remova também os volumes. **Essa operação descarta os dados de forma irreversível.**

```bash
docker compose -f infra/docker-compose.yml down -v
```

A modelagem das coleções fica em [database/](../database/README.md), e a conexão, no [backend](../backend/README.md).
