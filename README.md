# ⚽ Futebol Simulator

Um projeto em **Python** que simula partidas de futebol entre dois times fictícios.  
Foi desenvolvido para treinar **Programação Orientada a Objetos (POO)** com **herança, polimorfismo e composição**.

## 📂 Estrutura do Projeto
```
futebol-simulator/
│── README.md          # Documentação do projeto
│── main.py            # Script principal para executar a simulação
│── futebol/           # Pacote principal do jogo
│   ├── __init__.py    # Torna a pasta um módulo Python
│   ├── pessoa.py      # Classe Pessoa
│   ├── jogador.py     # Classe base Jogador
│   ├── goleiro.py     # Classe Goleiro
│   ├── atacante.py    # Classe Atacante
│   ├── meio_campo.py  # Classe MeioCampo
│   ├── zagueiro.py    # Classe Zagueiro
│   ├── times.py       # Classe Time
│   └── partida.py     # Classe Partida
```

## 📌 Funcionalidades
- Criação de jogadores com atributos como altura, velocidade e precisão.
- Diferentes posições com **comportamentos únicos**:
  - **Goleiro**: pode defender chutes.
  - **Atacante**: maior chance de marcar gols.
  - **Zagueiro**: pode desarmar adversários.
  - **Meio-Campo**: especialista em passes.
- Montagem de **times** com goleiro e jogadores de linha.
- Simulação de **partidas** com rodadas, gols, defesas e resultado final.

## 🛠️ Tecnologias
- Python 3.9+  
- POO (Herança, Polimorfismo, Composição)  
- Tipagem com **type hints**  

## ▶️ Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/FranciscoWan/simulador-de-futebol.git
   cd futebol-simulator
   ```
2. Execute o projeto:
   ```bash
   python main.py
   ```

## 🎮 Exemplo de Saída
```
Iniciando partida entre Leões e Tigres

--- Rodada 1 ---
Leões está atacando com João!
Atacante João chutou. GOL!
Rafael tentou defender. Não conseguiu defender!
GOOOOL do Leões!!!
...
===== Fim de Jogo =====
Time Leões - Gols: 2
Time Tigres - Gols: 1
Vitória do Leões!
```

## 📖 Conceitos Aplicados
- **Herança**: Jogadores herdam de Pessoa.
- **Polimorfismo**: cada posição redefine comportamentos (chute, passe, defesa).
- **Composição**: um Time é formado por jogadores e um goleiro.
- **Encapsulamento**: organização clara das classes.

## ✨ Melhorias Futuras
- Adicionar passes antes do chute (posse de bola).  
- Incluir faltas, cartões e prorrogação.  
- Criar uma interface gráfica com Tkinter ou Pygame.  

---

👉 Sugestão de nome: **`futebol-simulator`** (em inglês) ou **`simulador-de-futebol`** (em português).  
