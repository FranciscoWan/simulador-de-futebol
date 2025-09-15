import random
from .times import Times

class Partida:
    """Simula uma partida de futebol entre dois times."""

    def __init__(self, time1: Times, time2: Times) -> None:
        self.time1 = time1
        self.time2 = time2

    def simular(self) -> None:
        """Executa uma simulação simples de partida."""
        print(f"Iniciando partida entre {self.time1.nome} e {self.time2.nome}\n")
        for rodada in range(1, 6):  # 5 jogadas por time
            print(f"--- Rodada {rodada} ---")
            self.jogada(self.time1, self.time2)
            self.jogada(self.time2, self.time1)
        print("\n===== Fim de Jogo =====")
        print(self.time1)
        print(self.time2)
        if self.time1.gols > self.time2.gols:
            print(f"Vitória do {self.time1.nome}!")
        elif self.time2.gols > self.time1.gols:
            print(f"Vitória do {self.time2.nome}!")
        else:
            print("Empate!")

    def jogada(self, time_atacante: Times, time_defensor: Times) -> None:
        atacante = random.choice(time_atacante.jogadores)
        print(f"{time_atacante.nome} está atacando com {atacante.nome}!")
        if atacante.chute():
            if not time_defensor.goleiro.defender():
                print(f"GOOOOL do {time_atacante.nome}!!!")
                time_atacante.gols += 1