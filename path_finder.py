from math import inf
from itertools import permutations
from typing import List
from common import distancia
from mapa import Mapa


def calc_route_dist(mapa:Mapa, route: List[int]) -> float:
    prevId=route[0]
    dist=0
    for i in route[1::]:
        dist+=distancia(mapa.ponto(prevId),mapa.ponto(i))
        prevId=i
    return dist
def forca_bruta(mapa:Mapa):
    """
    Finds the optimal circuit through brute force, fixing the first point ((N-1)! circuits).
    :param mapa: Mapa
    :return: Tuple[List[int], float]
    """
    chaves = mapa.chaves()
    mdist = ([], inf)
    for resto in permutations(chaves[1:]):
        p = (chaves[0],) + resto
        dist = calc_route_dist(mapa, list(p) + [p[0]])
        if dist < mdist[1]:
            mdist = (p, dist)
    return mdist