import random
from .pessoa import Pessoa

class Jogador(Pessoa):
    """Classe base para representar um jogador de futebol.

    Atributos:
        nome: nome do jogador
        altura: altura em metros
        velocidade: valor de 0 a 100
        precisao: valor de 0 a 100
    """

    def __init__(self, nome: str, altura: float, velocidade: int, precisao: int) -> None:
        super().__init__(nome)
        self.altura = altura
        self.velocidade = velocidade  # escala de 0 a 100
        self.precisao = precisao      # escala de 0 a 100

    def passe(self, companheiro: "Jogador") -> None:
        """Executa um passe para outro jogador."""
        print(f"{self.nome} passou a bola para {companheiro.nome}.")

    def chute(self) -> bool:
        """Tenta um chute a gol, retorna True se foi gol."""
        chance = random.randint(0, 100)
        sucesso = chance < self.precisao
        print(f"{self.nome} chutou a bola {'em direção ao gol!' if sucesso else 'e errou o chute!'}")
        return sucesso
