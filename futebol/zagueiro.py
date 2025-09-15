import random
from .jogador import Jogador

class Zagueiro(Jogador):
    """Representa um zagueiro."""

    def desarme(self) -> bool:
        """Zagueiro tenta roubar a bola."""
        chance = random.randint(0, 100)
        sucesso = chance < (self.velocidade + 20)
        print(f"Zagueiro {self.nome} tentou desarmar. {'Conseguiu!' if sucesso else 'Falhou!'}")
        return sucesso