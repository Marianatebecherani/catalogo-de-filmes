# Backend

Diretório da API da aplicação: autenticação, regras de negócio, acesso ao MongoDB e integração com o TMDb.

Ainda não há código. A tecnologia prevista é Python com FastAPI. Ao implementar o backend, documente aqui:

- Versão do Python, gerenciador de dependências e instalação.
- Variáveis de ambiente, usando `.env.example` com valores fictícios. O token do TMDb deve ficar só no backend.
- Execução local, documentação da API (Swagger) e lista de endpoints.
- Comandos de testes e análise de código.

O provisionamento do MongoDB fica em [infra/](../infra/README.md), e a modelagem dos dados, em [database/](../database/README.md). Decisões que afetam outros componentes devem ser registradas em [docs/](../docs/README.md).
