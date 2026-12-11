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
    table = {}

    pontos=mapa.pontos.keys()
    perms=permutations(pontos)
    mdist = ([], inf)
    for p in perms:
        if table.get(p, -1) != -1:
            dist = table.get(p)
        else:
            dist=calc_route_dist(mapa,p)
            table[p] = dist
            table[p[::-1]] = dist
        if dist<mdist[1]:
            mdist=(p, dist)

    return mdist