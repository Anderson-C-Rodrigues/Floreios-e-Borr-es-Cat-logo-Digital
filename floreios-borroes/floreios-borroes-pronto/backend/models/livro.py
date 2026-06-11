from models.item_catalogo import ItemCatalogo


class Livro(ItemCatalogo):
    """Representa um livro da livraria."""

    def __init__(
        self,
        titulo: str,
        autor: str,
        preco: float,
        estoque: int,
        isbn: str = "",
        editora: str = "",
        ano_publicacao: int | None = None,
        descricao: str = "",
        imagem: str = "",
        categoria_id: int | None = None,
    ):
        super().__init__(titulo, preco)
        self.autor = autor
        self.__estoque = int(estoque)
        self.isbn = isbn
        self.editora = editora
        self.ano_publicacao = ano_publicacao
        self.descricao = descricao
        self.imagem = imagem
        self.categoria_id = categoria_id

    def exibir_detalhes(self):
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "preco": self.preco,
            "estoque": self.__estoque,
            "isbn": self.isbn,
            "editora": self.editora,
            "ano_publicacao": self.ano_publicacao,
            "descricao": self.descricao,
        }

    def get_estoque(self) -> int:
        return self.__estoque

    def atualizar_estoque(self, quantidade: int):
        if quantidade < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = quantidade

    def estoque_disponivel(self) -> bool:
        return self.__estoque > 0

    def validar(self):
        if not self.titulo or not self.autor:
            raise ValueError("Título e autor são obrigatórios.")
        if self.preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        if self.__estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        if self.isbn and not self.__validar_isbn():
            raise ValueError("ISBN inválido.")

    def __validar_isbn(self) -> bool:
        """Método privado para demonstrar encapsulamento."""
        somente_numeros = "".join(c for c in self.isbn if c.isdigit())
        return len(somente_numeros) in (10, 13)
