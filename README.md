# Catálogo de Filmes

Aplicação para registrar filmes assistidos, manter uma lista "Quero assistir", avaliar e comentar filmes e receber recomendações personalizadas. Os dados dos filmes vêm do TMDb, e os dados dos usuários ficam no MongoDB.

## Situação

Em desenvolvimento. Já existem o MongoDB local com Docker Compose ([infra/](infra/README.md)) e a estrutura do backend, com a conexão ao banco e a verificação de saúde ([backend/](backend/README.md)). As funcionalidades e o frontend ainda não foram implementados. Cada componente será documentado no próprio README à medida que for implementado.

## Stack prevista

| Camada | Tecnologia |
| --- | --- |
| Backend | Python com FastAPI |
| Banco de dados | MongoDB |
| Frontend | React com Vite |
| Catálogo de filmes | API do TMDb |

## Funcionalidades previstas

- Cadastro, login com JWT e perfil do usuário.
- Busca de filmes no TMDb, com filtros por gênero e ano.
- Lista pessoal com status (quero assistir, assistindo e assistido) e filtro por status.
- Avaliações com nota de 1 a 5, comentários e favoritos.
- Recomendações com o padrão Strategy (por perfil, filmes parecidos e populares).

## Estrutura

| Pasta | Responsabilidade |
| --- | --- |
| [backend/](backend/README.md) | API REST, regras de negócio e integração com o TMDb. |
| [database/](database/README.md) | Modelagem das coleções, índices e dados de exemplo. |
| [docs/](docs/README.md) | Documentação compartilhada, decisões e convenções. |
| [frontend/](frontend/README.md) | Interface web. |
| [infra/](infra/README.md) | Ambiente local (MongoDB) e implantação. |

## Convenções

- Commits seguem o [padrão de commits](docs/conventions/COMMIT.md).
- Branches: `main` guarda as versões entregues, `develop` integra o desenvolvimento e cada funcionalidade tem uma branch própria, integrada à `develop` por pull request.
