"""
Pacote principal do projeto Futebol Simulator.

Este pacote contém todas as classes relacionadas ao jogo de futebol, incluindo:
- Pessoa
- Jogador (classe base)
- Atacante
- Goleiro
- Zagueiro
- MeioCampo
- Time
- Partida
"""

from .pessoa import Pessoa
from .jogador import Jogador
from .goleiro import Goleiro
from .atacante import Atacante
from .meio_campo import MeioCampo
from .zagueiro import Zagueiro
from .times import Times
from .partida import Partida
