from abc import ABC, abstractmethod


class ItemCatalogo(ABC):
    """Classe abstrata base para itens do catálogo."""

    def __init__(self, titulo: str, preco: float):
        self.titulo = titulo
        self.preco = preco

    @abstractmethod
    def exibir_detalhes(self):
        pass
