# 📚 Floreios & Borrões

Sistema web full stack desenvolvido para representar o catálogo e a gestão de uma livraria física. O projeto reúne uma interface para clientes, painel administrativo, API backend e banco de dados PostgreSQL.

> Projeto acadêmico desenvolvido com foco em Programação Orientada a Objetos, integração web e operações CRUD.

## ✨ Funcionalidades

### Para clientes
- Consulta ao catálogo de livros
- Busca por título ou autor
- Filtros por categoria
- Visualização de preço e disponibilidade em estoque
- Página de detalhes dos livros

### Para administração
- Login administrativo
- Cadastro de livros
- Edição e exclusão de registros
- Controle de estoque
- Gerenciamento de informações como ISBN, editora, ano, descrição, preço, imagem e categoria

## 🛠️ Tecnologias

### Backend
- Python 3
- Flask
- Flask-CORS
- Psycopg2

### Frontend
- HTML5
- CSS3
- JavaScript Vanilla

### Banco de dados
- PostgreSQL
- Supabase

## 🧩 Programação Orientada a Objetos

O projeto aplica conceitos importantes de POO:

- Classe abstrata `ItemCatalogo`
- Herança entre `Livro` e `ItemCatalogo`
- Herança entre `Administrador` e `Usuario`
- Polimorfismo através do método `exibir_detalhes()`
- Encapsulamento com atributos privados
- Validações através de métodos privados
- Separação entre modelos, rotas e serviços

## 📁 Estrutura

O código principal está atualmente em:

```text
floreios-borroes/
└── floreios-borroes-pronto/
    ├── backend/
    ├── database/
    ├── docs/
    └── frontend/
```

### Backend
Contém a aplicação Flask, modelos orientados a objetos, rotas, serviços e configuração do banco.

### Frontend
Contém as interfaces do catálogo, detalhes dos livros, login e painel administrativo.

### Database
Contém o schema utilizado para criação das estruturas no PostgreSQL.

### Docs
Documentação complementar e diagrama UML do sistema.

## 🚀 Executando o projeto

A documentação completa de configuração, banco de dados e execução está disponível no README dentro da pasta:

```text
floreios-borroes/floreios-borroes-pronto/README.md
```

## 🔐 Observação sobre segurança

A autenticação presente nesta versão foi desenvolvida para fins acadêmicos e demonstração dos conceitos da disciplina. Em uma aplicação de produção, o sistema deve utilizar hash seguro de senhas e um mecanismo de autenticação mais robusto.

## 🎯 Objetivo do projeto

Além da construção de uma aplicação web funcional, o projeto teve como objetivo aplicar na prática conceitos de orientação a objetos, CRUD, integração entre frontend e backend e persistência de dados em banco PostgreSQL.
