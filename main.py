import math
from typing import List, Tuple

import feromona
from feromona import Feromona
from formigas import Formiga
from mapa import Mapa
from ponto import Ponto

NUM_FORMIGAS = 10
TEMP = 10
N = [(1, 1), (1, 2), (5,8), (9,3)]


def generate_map(n: List[Tuple[int, int]]) -> Mapa:
    res = []

    for x,y in n:
        res.append(Ponto(x, y))

    return Mapa(res)

def sim(formigas: List[Formiga], mapa: Mapa, feromona: Feromona, temp: int):
    for t in range(4):
        for f in formigas:
            f.move()
        feromona.evaporacao()

    min_dist = math.inf
    shortest_route = []
    for f in formigas:
        v = f.visited
        dist = f.distance_traveled
        if min_dist > dist:
            shortest_route = v
            min_dist = dist

        print(v)
        print(dist)

    print("-----------")
    print(min_dist)
    print(shortest_route)

if __name__ == '__main__':
    mapa = generate_map(N)
    feromona = Feromona(mapa)
    formigas = [Formiga(mapa, feromona) for _ in range(NUM_FORMIGAS)]

    sim(formigas, mapa, feromona, TEMP)

