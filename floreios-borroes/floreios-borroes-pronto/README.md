# Floreios & Borrões

Projeto acadêmico web desenvolvido para a disciplina de Programação Orientada a Objetos.

A proposta do sistema é oferecer um catálogo digital para uma livraria física, permitindo que clientes consultem livros, categorias, preços e disponibilidade em estoque. Funcionários administradores podem gerenciar o acervo por meio de um painel administrativo com operações de cadastro, edição e exclusão.

## Tecnologias utilizadas

### Backend
- Python 3
- Flask
- Flask-CORS
- Psycopg2
- PostgreSQL via Supabase

### Frontend
- HTML5
- CSS3
- JavaScript Vanilla

### Banco de dados
- Supabase PostgreSQL

## Funcionalidades

### Cliente
- Página inicial com identidade visual da livraria
- Catálogo digital de livros
- Busca por título ou autor
- Filtro visual por categorias
- Visualização de estoque
- Página de detalhes do livro

### Administrador
- Tela de login administrativa
- Cadastro de livros
- Edição de livros
- Exclusão de livros
- Controle de estoque
- Campos de ISBN, editora, ano, descrição, preço, imagem e categoria

## Requisitos de POO atendidos

- Mais de 5 classes
- Classe abstrata: `ItemCatalogo`
- Herança: `Livro` herda de `ItemCatalogo`; `Administrador` herda de `Usuario`
- Polimorfismo: método `exibir_detalhes()` sobrescrito nas classes
- Encapsulamento: atributo privado `__estoque`
- Método privado: `__validar_isbn()`
- Programa principal: `backend/main.py`
- CRUD de livros integrado ao banco

## Estrutura do projeto

```text
floreios-borroes-pronto/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── models/
│   ├── routes/
│   └── services/
├── database/
│   └── schema.sql
├── docs/
│   ├── diagrama_classes.md
│   └── uml_floreios_borroes.mmd
└── frontend/
    ├── index.html
    ├── catalogo.html
    ├── detalhes.html
    ├── login.html
    ├── admin.html
    ├── css/
    └── js/
```

## Como configurar o Supabase

1. Crie um projeto novo no Supabase.
2. Abra o menu **SQL Editor**.
3. Copie e execute o conteúdo do arquivo:

```text
database/schema.sql
```

4. No Supabase, copie os dados de conexão do PostgreSQL.
5. No backend, crie um arquivo chamado `.env` usando o `.env.example` como modelo.

Exemplo:

```env
DB_HOST=seu-host-do-supabase
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=sua-senha
DB_PORT=5432
DB_SSLMODE=require
```

Também é possível usar uma URL única:

```env
DATABASE_URL=postgresql://usuario:senha@host:5432/postgres?sslmode=require
```

## Como rodar o backend

Entre na pasta backend:

```bash
cd backend
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Rode o servidor:

```bash
python app.py
```

A API ficará disponível em:

```text
http://localhost:5000
```

Teste no navegador:

```text
http://localhost:5000/api/status
```

## Como rodar o frontend

Em outro terminal, entre na pasta frontend:

```bash
cd frontend
```

Rode um servidor simples:

```bash
python -m http.server 5500
```

Abra no navegador:

```text
http://localhost:5500
```

## Login administrativo de teste

```text
E-mail: admin@floreioseborroes.com
Senha: 123456
```

## Observação importante

Este projeto foi preparado para apresentação acadêmica. A autenticação é simples, com senha em texto no banco, porque o foco da atividade é Programação Orientada a Objetos, CRUD e integração web. Em um sistema real, seria necessário usar hash de senha e autenticação mais segura.
