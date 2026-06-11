from models.administrador import Administrador
from models.catalogo import Catalogo
from models.livro import Livro


def demonstrar_poo():
    livro = Livro(
        titulo="Dom Casmurro",
        autor="Machado de Assis",
        preco=39.90,
        estoque=10,
        isbn="9788535910663",
        editora="Editora Exemplo",
        ano_publicacao=1899,
        descricao="Romance clássico brasileiro.",
    )

    administrador = Administrador(
        nome="Anderson Rodrigues",
        email="admin@floreioseborroes.com",
    )

    catalogo = Catalogo()

    print("=== Demonstração de POO ===")
    print("Classe abstrata: ItemCatalogo")
    print("Herança: Livro herda de ItemCatalogo")
    print("Herança: Administrador herda de Usuario")
    print("Polimorfismo Livro:", livro.exibir_detalhes())
    print("Polimorfismo Administrador:", administrador.exibir_dados())
    print("Encapsulamento - estoque:", livro.get_estoque())
    print("Sobrecarga simulada - buscar sem filtro:", catalogo.buscar())
    print("Sobrecarga simulada - buscar por título:", catalogo.buscar(titulo="Dom Casmurro"))


if __name__ == "__main__":
    demonstrar_poo()
