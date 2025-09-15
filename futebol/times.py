from typing import List
from .goleiro import Goleiro
from .jogador import Jogador


class Times:
    """Representa um time de futebol."""

    def __init__(self, nome: str, jogadores: List[Jogador], goleiro: Goleiro) -> None:
        self.nome = nome
        self.jogadores = jogadores
        self.goleiro = goleiro
        self.gols = 0

    def __str__(self) -> str:
        return f"Time {self.nome} - Gols: {self.gols}"