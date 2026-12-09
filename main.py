import math
from typing import List, Tuple

import feromona
from feromona import Feromona
from formigas import Formiga
from mapa import Mapa
from ponto import Ponto

NUM_FORMIGAS = 10
TEMP = 1000
N = [(1, 1), (1, 2), (5,8), (9,3)]


def generate_map(n: List[Tuple[int, int]]) -> Mapa:
    res = []

    for x,y in n:
        res.append(Ponto(x, y))

    return Mapa(res)

def sim(formigas: List[Formiga], mapa: Mapa, feromona: Feromona, temp: int):
    for epoch in range(temp):
        for f in formigas:
            f.move()
        feromona.evaporacao()

    return mapa.shortest_route

#
# if __name__ == '__main__':
#     mapa = generate_map(N)
#     feromona = Feromona(mapa)
#     formigas = [Formiga(mapa, feromona) for _ in range(NUM_FORMIGAS)]
#
#     print(sim(formigas, mapa, feromona, TEMP))


