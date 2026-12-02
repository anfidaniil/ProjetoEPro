import math
from itertools import permutations
import time
from main import sim
from mapa import Mapa
from ponto import Ponto
from tests import gerar_mapa


def distancia(mapa):
    t=0
    for i in range(1:len(mapaN)):
        t=t+math.sqrt((mapa[i][1]-mapa[i-1][1])**2+(mapa[i][2]-mapa[i-1][2])**2)
    return t

def forca_bruta(n):
    mapaN=gerar_mapa(n)
    P=list(permutations(mapaN))
    S=[]
    for i in range(len(P)):
        S=S+[distancia(P[i])]
    return min(S)
