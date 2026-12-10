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

def sim(formigas: List[Formiga], mapa: Mapa, feromona: Feromona, temp: int):
    for epoch in range(temp):
        for f in formigas:
            f.move()
        feromona.evaporacao()

    distances_discovered = []
    for f in formigas:
        distances_discovered.append(f.distance_discovered)

    return mapa.shortest_route, distances_discovered

def iniciacao(mapa: Mapa, numero_formigas: int, qfer: float|int, evap: float|int) -> Tuple[List[Formiga], Feromona]:
    feromona = Feromona(mapa, qfer, evap)
    formigas = [Formiga(i, mapa, feromona) for i in range(numero_formigas)]

    return formigas, feromona

