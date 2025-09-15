class Pessoa:
    """Representa uma pessoa genérica com nome."""

    def __init__(self, nome: str) -> None:
        self.nome = nome

    def __str__(self) -> str:
        return f"{self.nome}"