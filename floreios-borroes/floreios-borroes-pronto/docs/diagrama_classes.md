# Diagrama de Classes — Floreios & Borrões

Este diagrama apresenta as principais classes do backend orientado a objetos.

```mermaid
classDiagram
    class ItemCatalogo {
        <<abstract>>
        +titulo: str
        +preco: float
        +exibir_detalhes()*
    }

    class Livro {
        +autor: str
        -__estoque: int
        +isbn: str
        +editora: str
        +ano_publicacao: int
        +descricao: str
        +imagem: str
        +categoria_id: int
        +exibir_detalhes()
        +get_estoque()
        +atualizar_estoque(quantidade)
        +estoque_disponivel()
        +validar()
        -__validar_isbn()
    }

    class Usuario {
        +nome: str
        +email: str
        +exibir_dados()
    }

    class Administrador {
        +exibir_dados()
    }

    class Categoria {
        +nome: str
        +exibir_detalhes()
    }

    class Catalogo {
        +buscar(titulo, autor, categoria)
    }

    ItemCatalogo <|-- Livro
    Usuario <|-- Administrador
    Catalogo ..> Livro
    Livro --> Categoria
```

## Relação com os requisitos da G2

- `ItemCatalogo` é a classe abstrata.
- `Livro` herda de `ItemCatalogo`.
- `Administrador` herda de `Usuario`.
- `exibir_detalhes()` e `exibir_dados()` demonstram polimorfismo.
- `Livro.__estoque` demonstra atributo privado.
- `Livro.__validar_isbn()` demonstra método privado.
- `Catalogo.buscar()` demonstra sobrecarga simulada por parâmetros opcionais.
