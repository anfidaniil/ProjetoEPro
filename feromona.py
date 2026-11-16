from mapa import Mapa
from ponto import Ponto


QFer = 1
Evap = 0.5


class Feromona:

    def __init__(self, mapa: Mapa):
        self.visited_routes = {}
        for i in list(mapa.pontos.keys()):
            for j in range(i, len(mapa.pontos)):
                self.visited_routes[(i, j)] = QFer


    def F(self, p_i1: int, p_i2: int):
        key = str(sorted([p_i1,p_i2]))
        return self.visited_routes.get(key, QFer)

    def add_route(self, p_i1: int, p_i2: int, feromone):
        key = str(sorted([p_i1,p_i2]))

        self.visited_routes[key] = self.visited_routes.get(key, QFer) + feromone

    def evaporacao(self):
        #what is the "variável aleatória exponencial de valor médio"?
        pass