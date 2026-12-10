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

def forca_bruta(mapa:Mapa):
    """
    Finds the optimal route through brute force.

    Returns a tuple of the route in mapa.pontos keys for the points and the distance of the route


    :param mapa: Mapa
    :return: Tuple[List[int], float]
    """

    pontos=mapa.pontos.keys()
    perms=permutations(pontos)
    mdist = ([], inf)
    for p in perms:
        dist=calc_route_dist(mapa,p)
        if dist<mdist[1]:
            mdist=(p, dist)

    return mdist