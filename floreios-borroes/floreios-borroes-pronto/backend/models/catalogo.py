class Catalogo:
    """Classe responsável por representar buscas no catálogo."""

    def buscar(self, titulo=None, autor=None, categoria=None):
        """
        Sobrecarga simulada em Python por parâmetros opcionais:
        buscar()
        buscar(titulo='...')
        buscar(titulo='...', categoria='...')
        """
        filtros = {}

        if titulo:
            filtros["titulo"] = titulo
        if autor:
            filtros["autor"] = autor
        if categoria:
            filtros["categoria"] = categoria

        return filtros
