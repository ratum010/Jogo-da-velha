"""Regras do jogo, sem nada de web."""
import random


class Tabuleiro:
    VITORIAS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
                (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))

    def __init__(self, casas=None):
        self.casas = list(casas) if casas else [" "] * 9

    def livres(self):
        return [i for i, c in enumerate(self.casas) if c == " "]

    def marcar(self, posicao, simbolo):
        if posicao not in self.livres():
            return False
        self.casas[posicao] = simbolo
        return True

    def linha_vencedora(self):
        for a, b, c in self.VITORIAS:
            if self.casas[a] == self.casas[b] == self.casas[c] != " ":
                return (a, b, c)
        return None

    def vencedor(self):
        linha = self.linha_vencedora()
        return self.casas[linha[0]] if linha else None

    def terminou(self):
        return bool(self.vencedor()) or not self.livres()


class Jogador:
    def __init__(self, simbolo):
        self.simbolo = simbolo


class ComputadorFacil(Jogador):
    def escolher(self, tabuleiro):
        return random.choice(tabuleiro.livres())


class ComputadorDificil(Jogador):
    """Usa minimax: testa todas as jogadas possíveis e nunca perde."""

    def escolher(self, tabuleiro):
        notas = {p: self._avaliar(tabuleiro, p, self.simbolo)
                 for p in tabuleiro.livres()}
        melhor = max(notas.values())
        return random.choice([p for p, n in notas.items() if n == melhor])

    def _avaliar(self, tabuleiro, posicao, simbolo):
        """Nota da jogada para quem a faz: 1 vence, 0 empata, -1 perde."""
        copia = Tabuleiro(tabuleiro.casas)
        copia.marcar(posicao, simbolo)
        if copia.vencedor():
            return 1
        if not copia.livres():
            return 0
        outro = "O" if simbolo == "X" else "X"
        return -max(self._avaliar(copia, p, outro) for p in copia.livres())


class JogoDaVelha:
    NIVEIS = {"facil": ComputadorFacil, "dificil": ComputadorDificil}

    def __init__(self, nivel="facil", casas=None):
        self.nivel = nivel if nivel in self.NIVEIS else "facil"
        self.tabuleiro = Tabuleiro(casas)
        self.humano = Jogador("X")
        self.computador = self.NIVEIS[self.nivel]("O")

    @classmethod
    def novo(cls, nivel):
        jogo = cls(nivel)
        if random.choice((True, False)):  # sorteia quem começa
            jogo._vez_do_computador()
        return jogo

    def jogar(self, posicao):
        """Jogada da pessoa e resposta do computador. False se for inválida."""
        if self.tabuleiro.terminou():
            return False
        if not self.tabuleiro.marcar(posicao, self.humano.simbolo):
            return False
        if not self.tabuleiro.terminou():
            self._vez_do_computador()
        return True

    def _vez_do_computador(self):
        posicao = self.computador.escolher(self.tabuleiro)
        self.tabuleiro.marcar(posicao, self.computador.simbolo)
