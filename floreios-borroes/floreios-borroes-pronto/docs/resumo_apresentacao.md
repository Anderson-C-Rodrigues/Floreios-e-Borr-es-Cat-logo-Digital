# Resumo para apresentação

## Problema
A livraria possui um acervo físico amplo e rotativo. Sem um catálogo digital, os clientes não conseguem saber se um livro está disponível antes de se deslocarem até o local.

## Solução
Foi desenvolvido um sistema web com catálogo digital, busca por livros, visualização de estoque e painel administrativo para gerenciamento do acervo.

## Principais recursos
- Catálogo digital
- Busca por título, autor e categoria
- Detalhes do livro
- Status de estoque
- Login administrativo
- CRUD de livros

## Pontos de POO para apresentar
- Classe abstrata: `ItemCatalogo`
- Herança: `Livro` e `Administrador`
- Polimorfismo: métodos `exibir_detalhes()` e `exibir_dados()`
- Encapsulamento: atributo `__estoque`
- Método privado: `__validar_isbn()`
- Sobrecarga simulada: `Catalogo.buscar()` com parâmetros opcionais
