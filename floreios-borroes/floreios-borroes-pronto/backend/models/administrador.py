from models.usuario import Usuario


class Administrador(Usuario):
    """Administrador herda de Usuario."""

    def __init__(self, nome: str, email: str):
        super().__init__(nome, email)

    def exibir_dados(self):
        """Polimorfismo: redefine o método da classe Usuario."""
        return {
            "tipo": "Administrador",
            "nome": self.nome,
            "email": self.email,
        }
