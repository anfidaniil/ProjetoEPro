import math
import random

from mapa import Mapa
from modes import Mode

QFer = 100
Evap = 0.10


class Feromona:

    def __init__(self, mapa: Mapa):
        self.visited_routes = {}
        for primeiroponto in list(mapa.pontos.keys()):
            for segundoponto in range(primeiroponto, len(mapa.pontos)):
                self.visited_routes[(primeiroponto, segundoponto)] = QFer


    def F(self, p_i1: int, p_i2: int):
        key = tuple(sorted([p_i1,p_i2]))
        return self.visited_routes.get(key, QFer)

    def add_route(self, p_i1: int, p_i2: int, feromone):
        key = tuple(sorted([p_i1,p_i2]))
        self.visited_routes[key] = self.visited_routes.get(key, QFer) + feromone

    def calc_valor_medio_de_evap(self):
        value = random.random()
        while value == 0 or value == 1:
            value = random.random()

        value *= Evap

        return 1 - math.exp(value)

    def evaporacao(self):
        #what is the "variável aleatória exponencial de valor médio"?
        vaevm = self.calc_valor_medio_de_evap()
        for k in self.visited_routes.keys():
            self.visited_routes[k] -= self.visited_routes[k] * vaevm

    def calc_feromona_depositada(self, formiga, p1, p2):
        if formiga.mode == Mode.VOLTA:
            (i, minimo) = formiga.mapa.shortest_route
            quantidade = (QFer * minimo)/formiga.tot
            self.add_route(p1, p2, quantidade)

