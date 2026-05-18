# Memory Journey API

API desenvolvida para um projeto de uma rede social de memorias de viagem. A aplicação permite cadastrar usuarios, criar posts com localização, comentar, curtir posts e criar relações de seguidores entre usuarios.

## Tema

O tema escolhido foi uma plataforma chamada **Memory Journey**, voltada ao registro de fotos de viagens. Cada usuário pode publicar uma postagem com descrição, imagens e local visitado. A API tambem registra interações sociais, como seguir outros usuários e curtir posts.

## Bancos De Dados Usados

O projeto usa três bancos porque cada um atende melhor uma parte do domínio:

- **PostgreSQL / Neon**: armazena dados estruturados dos usuarios e sessões. Foi escolhido porque usuarios possuem campos bem definidos, como nome, username, email, senha e data de criacao.
- **MongoDB Atlas**: armazena posts. Foi escolhido porque posts possuem estrutura mais flexivel, com listas de imagens e comentarios embutidos no mesmo documento.
- **Neo4j Aura**: armazena relacionamentos. Foi escolhido porque seguidores, curtidas e visitas a locais sao naturalmente representados como grafo.

## Backend

O backend foi implementado com **FastAPI** em Python.

Principais modulos:

- `app/routes`: define os endpoints HTTP.
- `app/services`: concentra as regras de acesso aos bancos.
- `app/models`: contem modelos SQLAlchemy e modelos Pydantic dos posts.
- `app/schemas`: contem schemas de entrada e saida da API.
- `app/database`: configura conexoes com PostgreSQL, MongoDB e Neo4j.

Rotas principais:

- `POST /auth/register`: cadastra usuario com senha usando bcrypt.
- `POST /auth/login`: autentica usuario e retorna um token simples baseado no ID do usuario.
- `GET /users/`: lista usuarios com contagem de seguidores e seguindo.
- `POST /users/{user_id}/follow`: cria relacionamento `FOLLOWS` no Neo4j.
- `POST /posts/`: cria post no MongoDB e cria `Post`, `Location` e `VISITED` no Neo4j.
- `POST /posts/{post_id}/like`: cria `LIKED` no Neo4j e incrementa `likesCount` no MongoDB.
- `POST /posts/{post_id}/unlike`: remove `LIKED` no Neo4j e decrementa `likesCount` no MongoDB.

## Recursos Necessarios

Para executar em um ambiente sem preparacao previa, instale ou configure:

- Python 3.11 ou superior.
- Conta/projeto no Neon ou outro PostgreSQL acessivel.
- Cluster no MongoDB Atlas.
- Instancia no Neo4j Aura.
- Git, opcional mas recomendado.

## Configuracao Do Ambiente

Clone o projeto e entre na pasta:

```powershell
git clone <url-do-repositorio>
cd Memory-Journey-API
```

Crie e ative um ambiente virtual:

```powershell
python -m venv venv
.\venv\Scripts\activate
```

Instale as dependencias:

```powershell
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto com base no exemplo abaixo:

```env
NEON_DATABASE_URL=postgresql://usuario:senha@host/database
CLOUDINARY_URL=cloudinary://<api_key>:<api_secret>@<cloud_name>
MONGO_DATABASE_URL=mongodb+srv://usuario:senha@cluster.mongodb.net/?appName=Dev-Cluster
MONGO_DATABASE_NAME=memory_journey
NEO4J_URI=neo4j+s://<database_id>.databases.neo4j.io
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=<senha>
NEO4J_DATABASE=neo4j
AURA_INSTANCEID=<database_id>
AURA_INSTANCENAME=<instance_name>
```

`CLOUDINARY_URL` ainda nao e usado diretamente nas rotas atuais, mas permanece no `.env` porque o projeto ja preve upload de imagens.

## Preparacao Dos Bancos

### PostgreSQL

Execute os scripts nesta ordem:

```sql
-- postgreSql/extensions.sql
CREATE EXTENSION IF NOT EXISTS pgcrypto;
```

Depois execute:

```text
postgreSql/tables.sql
postgreSql/indexes.sql
```

### MongoDB Atlas

No database definido em `MONGO_DATABASE_NAME`, execute:

```javascript
db.posts.createIndex({ userId: 1, data: -1 })
db.posts.createIndex({ "localizacao.nome": 1 })
```

A colecao `posts` sera criada automaticamente no primeiro insert.

### Neo4j Aura

Execute o arquivo:

```text
neo4j/relations.cyp
```

Ele cria constraints para:

- `User.id`
- `Post.id`
- `Location.nome`

O arquivo tambem possui exemplos dos relacionamentos usados pela API.

## Como Executar

Com o ambiente virtual ativo:

```powershell
uvicorn app.main:app --reload
```

Acesse a documentacao interativa:

```text
http://127.0.0.1:8000/docs
```

## Fluxo Basico De Teste

1. Crie usuarios em `POST /auth/register`.
2. Faca login em `POST /auth/login`.
3. Use o token retornado nas rotas protegidas:

```text
Authorization: Bearer <access_token>
```

4. Teste seguidores:

```text
POST /users/{id_do_usuario}/follow
GET /users/{id_do_usuario}/followers
GET /users/{id_do_usuario}/following
```

5. Crie posts:

```text
POST /posts/
GET /posts/
GET /posts/{post_id}
```

6. Teste comentarios:

```text
POST /posts/{post_id}/comments
DELETE /posts/{post_id}/comments/{comment_id}
```

7. Teste curtidas:

```text
POST /posts/{post_id}/like
POST /posts/{post_id}/unlike
```

<!--
## Observacoes E Limitacoes

- O token de login ainda e simplificado: ele usa o UUID do usuario como `access_token`. Para producao, o correto seria usar JWT assinado.
- Usuarios antigos criados antes da troca para bcrypt podem nao conseguir logar. Para testar login, crie novos usuarios via `/auth/register`.
- `PUT /posts/{post_id}` atualiza o documento no MongoDB, mas ainda nao atualiza `Location` ou `VISITED` no Neo4j caso a localizacao seja alterada.
- As operacoes entre MongoDB e Neo4j nao sao transacionais. Se uma operacao em um banco falhar depois da outra ter sido concluida, pode ser necessario ajuste manual.
- Ao deletar usuario, o no `User` e suas relacoes sao removidos do Neo4j, mas posts antigos desse usuario no MongoDB nao sao removidos automaticamente.
- Alguns arquivos de service ainda estao vazios porque representam funcionalidades futuras: feed, recomendacao, comentarios e likes separados.
-->