from .jogador import Jogador

class MeioCampo(Jogador):
    """Representa um meio-campista."""

    def passe(self, companheiro: Jogador) -> None:
        print(f"Meio-campo {self.nome} fez um passe inteligente para {companheiro.nome}.")
