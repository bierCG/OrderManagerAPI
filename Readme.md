## Order Manager API ##

API REST para gerenciamento de pedidos, clientes e produtos.
O projeto simula um cenário comum de backend, com regras de negócio separadas por camadas, autenticação via JWT e testes automatizados.

A ideia foi focar em organização, clareza e boas práticas de API em Python.

# Tecnologias usadas

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT (autenticação e autorização)
- Pytest

# Estrutura do projeto

app/
 ├─ main.py
 ├─ core/         # configurações, segurança e exceções
 ├─ database/     # conexão e base do banco
 ├─ models/       # modelos ORM
 ├─ repositories/ # acesso a dados
 ├─ schemas/      # schemas Pydantic
 ├─ services/     # regras de negócio
 ├─ routers/      # endpoints da API
tests/
 ├─ repositories/
 ├─ services/


A aplicação segue uma separação clara entre camada de API, serviços e repositórios, facilitando testes e manutenção.

# Funcionalidades

- Cadastro e listagem de clientes
- Cadastro e listagem de produtos
- Criação e consulta de pedidos
- Autenticação com JWT
- Controle de acesso por perfil (user / admin)

# Configuração do ambiente

Crie um arquivo .env baseado no .env.example (ou ajuste o existente):

DATABASE_URL=postgresql://usuario:senha@localhost:5432/order_manager
JWT_KEY=sua_chave_secreta
ALGORITHM=HS256

# Rodando o projeto

Instale as dependências:
pip install -r requirements.txt

Inicie a aplicação:
uvicorn app.main:app --reload

A API ficará disponível em:
http://localhost:8000

Documentação automática:
http://localhost:8000/docs

# Autenticação

A API utiliza JWT para autenticação.

Existem dois perfis:
- user
- admin

Algumas rotas exigem permissões específicas, validadas a partir do token.

# Rodando os testes

Os testes utilizam banco de dados isolado e variáveis próprias de ambiente.

Para executar:
pytest

Os testes cobrem principalmente:
- regras de negócio (services)
- acesso a dados (repositories)

Observações

Este projeto foi desenvolvido com foco em backend e arquitetura de API, priorizando organização, clareza e testabilidade, simulando um cenário próximo ao de aplicações reais.