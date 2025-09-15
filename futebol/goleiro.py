import random
from .jogador import Jogador

class Goleiro(Jogador):
    """Representa um goleiro."""

    def __init__(self, nome: str, altura: float, velocidade: int, precisao: int, envergadura: float) -> None:
        super().__init__(nome, altura, velocidade, precisao)
        self.envergadura = envergadura

    def defender(self) -> bool:
        """Tenta defender um chute."""
        chance = random.randint(0, 100)
        sucesso = chance < (self.velocidade + self.precisao) // 2
        print(f"{self.nome} tentou defender. {'Defendeu!' if sucesso else 'Não conseguiu defender!'}")
        return sucesso

    # Polimorfismo
    def passe(self, companheiro: Jogador) -> None:
        print(f"Goleiro {self.nome} passou a bola para {companheiro.nome}.")

    def chute(self) -> bool:
        print(f"Goleiro {self.nome} chutou a bola para frente.")
        return False