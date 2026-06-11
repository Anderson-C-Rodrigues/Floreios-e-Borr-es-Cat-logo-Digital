class Categoria:
    def __init__(self, nome: str):
        self.nome = nome

    def exibir_detalhes(self):
        return {"nome": self.nome}
