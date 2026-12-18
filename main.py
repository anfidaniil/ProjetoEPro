from typing import List, Tuple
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

def sim(formigas: List[Formiga], mapa: Mapa, feromona: Feromona, temp: int, mov:int, evap:int):

    for i in range(len(formigas)):
        for _ in range(i):
            formigas[i].move()
        if i % evap == 0:
            feromona.evaporacao()

    for epoch in range(temp-len(formigas)):
        if epoch % mov == 0:
            for f in formigas:
                f.move()
        if epoch % evap == 0:
            feromona.evaporacao()

    return mapa.shortest_route

def iniciacao(mapa: Mapa, numero_formigas: int, qfer: float|int, perc: float|int, alpha: float|int = 1, beta:float|int = 1) -> Tuple[List[Formiga], Feromona]:
    feromona = Feromona(mapa, qfer, perc)
    formigas = [Formiga(id = i,
                        mapa = mapa,
                        feromona = feromona,
                        alpha = alpha,
                        beta = beta) for i in range(numero_formigas)]
    return formigas, feromona