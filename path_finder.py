from math import inf
from itertools import permutations
from typing import List

from common import distancia
from mapa import Mapa


def calc_route_dist(mapa:Mapa, route: List[int]) -> float:
    prevId=route[0]
    dist=0
    for i in route[1::]:
        dist+=distancia(mapa.pontos[prevId],mapa.pontos[i])
        prevId=i
    return dist

def getKey(route: List[int]):
    res, resRev = "", ""
    for i in route:
        res += str(i)
        resRev = str(i) + resRev
    return res, resRev

def forca_bruta(mapa:Mapa):
    """
    Finds the optimal route through brute force.

    Returns a tuple of the route in mapa.pontos keys for the points and the distance of the route


    :param mapa: Mapa
    :return: Tuple[List[int], float]
    """
    chaves = list(mapa.pontos.keys())

    mdist = ([], inf)
    for resto in permutations(chaves[1:]):
        p = (chaves[0],) + resto
        dist = calc_route_dist(mapa, list(p) + [p[0]])
        if dist < mdist[1]:
            mdist = (p, dist)

    return mdist