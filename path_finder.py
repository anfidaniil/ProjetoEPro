import math
from itertools import permutations
import time
from typing import List

from main import sim
from mapa import Mapa
from ponto import Ponto

def distancia(p1:Ponto, p2:Ponto):
    return round(math.sqrt((p1.x-p2.x)**2+(p1.y-p2.y)**2),10)

def calc_route_dist(mapa:Mapa, route: List[int]) -> float:
    prevId=route[0]
    dist=0
    for i in route[1::]:
        dist+=distancia(mapa.pontos[prevId],mapa.pontos[i])
        prevId=i
    return dist

def forca_bruta(mapa:Mapa):
    pontos=mapa.pontos.keys()
    perms=permutations(pontos)
    mdist = (math.inf, [])
    for p in perms:
        dist=calc_route_dist(mapa,p)
        if dist<mdist[0]:
            mdist=(dist,  p)

    return mdist