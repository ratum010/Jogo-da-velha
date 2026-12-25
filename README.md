# Jogo da Velha

Jogo da velha na web, em Python (Flask) com orientação a objetos, contra o computador.

## Funcionalidades
- Níveis Fácil (jogadas aleatórias) e Impossível (algoritmo minimax)
- Sorteio de quem começa
- Placar salvo na sessão do navegador

## Como rodar
    pip install -r requirements.txt
    python app.py

Acesse o link fornecido pelo Flask

## Estrutura
- `jogo.py`: regras (`Tabuleiro`, `Jogador`, computadores e `JogoDaVelha`)
- `app.py`: rotas do Flask
- `templates/` e `static/`: interface
