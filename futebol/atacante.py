import random
from .jogador import Jogador

class Atacante(Jogador):
    """Representa um atacante."""

    def chute(self) -> bool:
        """Atacantes têm maior chance de gol."""
        chance = random.randint(0, 100)
        sucesso = chance < (self.precisao + 20)
        print(f"Atacante {self.nome} chutou {'em direção ao gol!' if sucesso else 'mas errou!'}")
        return sucesso