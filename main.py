from futebol.atacante import Atacante
from futebol.goleiro import Goleiro
from futebol.meio_campo import MeioCampo
from futebol.partida import Partida
from futebol.times import Times
from futebol.zagueiro import Zagueiro


# ---------------- Simulação ----------------
if __name__ == "__main__":

    goleiro1 = Goleiro("Carlos", 1.90, 80, 70, 2.00)
    goleiro2 = Goleiro("Rafael", 1.85, 75, 65, 1.95)

    time1_jogadores = [
        Atacante("João", 1.80, 85, 75),
        MeioCampo("Pedro", 1.78, 82, 70),
        Zagueiro("Lucas", 1.85, 70, 60)
    ]

    time2_jogadores = [
        Atacante("Marcos", 1.82, 88, 78),
        MeioCampo("Tiago", 1.76, 80, 72),
        Zagueiro("Felipe", 1.87, 72, 65)
    ]

    time1 = Times("Leões", time1_jogadores, goleiro1)
    time2 = Times("Tigres", time2_jogadores, goleiro2)

    partida = Partida(time1, time2)
    partida.simular()
