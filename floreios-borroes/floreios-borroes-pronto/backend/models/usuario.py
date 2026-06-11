class Usuario:
    """Classe base de usuário."""

    def __init__(self, nome: str, email: str):
        self.nome = nome
        self.email = email

    def exibir_dados(self):
        return {
            "nome": self.nome,
            "email": self.email,
        }
