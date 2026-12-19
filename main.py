import random
from typing import List, Tuple

from cap import CAP
from event import Evento
from feromona import Feromona
from formigas import Formiga
from mapa import Mapa
from ponto import Ponto

NUM_FORMIGAS = 10
TEMP = 1000
N = [(1, 1), (1, 2), (5,8), (9,3)]


def create_map_from_points(n: List[Tuple[int, int]]) -> Mapa:
    res = []
    for x,y in n:
        res.append(Ponto(x, y))
    return Mapa(res)

class Simulacao:
    """
    Discrete stochastic simulation by sequencing of pending events.
    Ant movements happen with exponential intervals of mean `mov`,
    evaporations with exponential intervals of mean `evap`.
    The simulation can be advanced in blocks with avancar(duracao).
    """
    def __init__(
            self,
            formigas: List[Formiga],
            mapa: Mapa, feromona: Feromona,
            mov: float,
            evap: float):

        self.formigas = formigas
        self.mapa = mapa
        self.feromona = feromona
        self.mov = mov
        self.evap = evap
        self.tempo = 0.0
        self.cap = CAP()
        for f in formigas:
            self.cap.adicionar(Evento(random.expovariate(1 / mov), "movimento", f))
            self.cap.adicionar(Evento(random.expovariate(1 / evap), "evaporacao"))

    def avancar(self, duracao: float):
        fim = self.tempo + duracao
        while not self.cap.vazia() and self.cap.tempo_proximo() <= fim:
            e = self.cap.proximo()
            if e.tipo == "movimento":
                e.formiga.move()
                self.cap.adicionar(Evento(e.tempo + random.expovariate(1 / self.mov),
                "movimento", e.formiga))
            else:
                self.feromona.evaporacao()
                self.cap.adicionar(Evento(e.tempo + random.expovariate(1 / self.evap),
                "evaporacao"))
                self.tempo = fim

        return self.mapa.melhor_percurso()

def sim(formigas: List[Formiga], mapa: Mapa, feromona: Feromona, temp: float, mov: float, evap:
float):
    """Runs a whole simulation of duration temp and returns the shortest circuit found."""
    return Simulacao(formigas, mapa, feromona, mov, evap).avancar(temp)

def iniciacao(mapa: Mapa, numero_formigas: int, qfer: float|int, perc: float|int, alpha: float|int = 1, beta:float|int = 1) -> Tuple[List[Formiga], Feromona]:
    feromona = Feromona(mapa, qfer, perc)
    formigas = [Formiga(id = i,
                        mapa = mapa,
                        feromona = feromona,
                        alpha = alpha,
                        beta = beta) for i in range(numero_formigas)]
    return formigas, feromona

if __name__ == "__main__":
    # Parâmetros (nomes do enunciado)
    PONTOS = [(1, 1), (1, 2), (5, 8), (9, 3), (4, 4), (7, 7)]
    TEMP, NUM, QFER, ALPHA, BETA, MOV, EVAP, PERC = 1000, 10, 1, 1, 2, 1, 1, 0.5
    mapa = create_map_from_points(PONTOS)
    formigas, feromona = iniciacao(mapa, NUM, QFER, PERC, ALPHA, BETA)
    percurso, comprimento = sim(formigas, mapa, feromona, TEMP, MOV, EVAP)
    print("Circuito mais curto encontrado:", percurso + [percurso[0]])
    print("Comprimento:", round(comprimento, 4))