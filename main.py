from typing import List, Tuple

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

def sim(numFormigas: int, mapa: Mapa, temp: int):
    pass


if __name__ == '__main__':
    mapa = generate_map(N)
    f1 = Formiga(mapa)
    f2 = Formiga(mapa)

    for f in [f1, f2]:
        print(f.visited)


