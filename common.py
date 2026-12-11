from math import sqrt
from ponto import Ponto


def distancia(p1:Ponto, p2:Ponto):
    return round(sqrt((p1.x-p2.x)**2+(p1.y-p2.y)**2),10)