import math
import random

from mapa import Mapa
from modes import Mode


class Feromona:

    """
    Class that stores all the information about pheromones present between the routes.

    Attributes
    ----------
    visited_routes: Dict[Tuple[int], int]
        Stores the quantity of pheromone present on between two points on the map.
        Uses Tuple[int, int] as a key, where int's are the keys into the mapa.pontos.

    QFer: float, int
        Quantity of pheromone at the start of the simulation to be deposited at every route.

    evap: float
        Max rate of evaporation per time. Should be in the range of [0, 1] in order to be useful.
    """

    def __init__(self, mapa: Mapa, qfer: float|int, evap: float|int):
        self.visited_routes = {}
        self.QFer = qfer
        self.evap = evap
        for primeiroponto in list(mapa.pontos.keys()):
            for segundoponto in range(primeiroponto, len(mapa.pontos)):
                self.visited_routes[(primeiroponto, segundoponto)] = self.QFer


    def F(self, p_i1: int, p_i2: int):
        key = tuple(sorted([p_i1,p_i2]))
        return self.visited_routes.get(key, self.QFer)

    def add_route(self, p_i1: int, p_i2: int, feromone):
        key = tuple(sorted([p_i1,p_i2]))
        self.visited_routes[key] = self.visited_routes.get(key, self.QFer) + feromone

    def calc_valor_medio_de_evap(self) -> float:
        #Returns the percentage of pheromone to be left after evaporacao()

        value = random.random()
        while value == 0 or value == 1:
            value = random.random()

        value *= self.evap

        return 1 - math.exp(value)

    def evaporacao(self):
        #Evaporates pheromones from every route.
        #The amount of pheromones evaporated is given by the function calc_valor_medio_de_evap()

        vaevm = self.calc_valor_medio_de_evap()
        for k in self.visited_routes.keys():
            self.visited_routes[k] -= self.visited_routes[k] * vaevm

    def calc_feromona_depositada(self, formiga, p1, p2):
        if formiga.mode == Mode.VOLTA:
            (i, minimo) = formiga.mapa.shortest_route
            quantidade = (self.QFer * minimo)/formiga.tot
            self.add_route(p1, p2, quantidade)

