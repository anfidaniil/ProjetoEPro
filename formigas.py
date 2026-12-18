import random
from random import choice

from common import distancia
from feromona import Feromona
from mapa import Mapa
from modes import Mode


class Formiga:

    """

    Class that represents an Ant.

    Methods
    -------
    move()
        Moves the formiga to the next position, based on the mode of the formiga.
    """

    def __init__(self, id: int, mapa: Mapa, feromona: Feromona, alpha:float|int = 1, beta:float|int= 1):
        self.id = id
        self.alpha = alpha
        self.beta = beta

        self.mapa = mapa
        self.feromona = feromona
        self.tot = 0
        self.visited = []
        self.not_visited = list(self.mapa.pontos.keys())

        ponto_inicial = self.choose_next_point()
        self.ponto_inicial = ponto_inicial
        assert(ponto_inicial != -1)
        self.visited.append(ponto_inicial)
        self.not_visited.remove(ponto_inicial)
        self.distance_traveled = 0
        self.mode = Mode.IDA

        self.distance_discovered = []

    def define_probs(self):
        probs = []
        dists = []
        ponto_atual = self.visited[-1]
        p1 = self.mapa.pontos[ponto_atual]
        for ponto_candidato in self.not_visited:
            p2 = self.mapa.pontos[ponto_candidato]
            dist = distancia(p1, p2)
            assert(dist != 0)

            probs.append(self.feromona.F(ponto_atual, ponto_candidato)**self.alpha / dist**self.beta)
            dists.append(dist)

        soma_probs = sum(probs)
        assert soma_probs != 0
        probs = [x / soma_probs for x in probs]

        for i in range(1, len(probs)):
            probs[i] = probs[i] + probs[i-1]

        return probs

    def choose_next_point(self) -> int:
        if not self.not_visited:
            self.change_mode(Mode.VOLTA)
            return -1
        if not self.visited:
            return choice(self.not_visited)

        probs = self.define_probs()
        p = random.random()
        for i in range(len(probs)):
            if p <= probs[i]: return self.not_visited[i]

        return self.not_visited[-1]


    def move(self):
        """
        Moves the formiga to the next position, based on the mode of the formiga.
        If mode is IDA, uses the function forward, else uses the function volta
        :return: None
        """
        if self.mode == Mode.IDA:
            self.forward()
        elif self.mode == Mode.VOLTA:
            self.volta()

    def forward(self):
        new_pos = self.choose_next_point()
        if new_pos == -1: return
        self.update_dist(self.visited[-1], new_pos)
        self.visited.append(new_pos)
        self.not_visited.remove(new_pos)

    def volta(self):
        if len(self.visited) <= 1:
            self.change_mode(Mode.IDA)
            return
        ponto = self.visited.pop()
        ponto_anterior = self.visited[-1]
        self.update_dist(ponto, ponto_anterior)
        self.feromona.calc_feromona_depositada(self, ponto, ponto_anterior)
        if ponto not in self.visited:
            self.not_visited.append(ponto)

    def change_mode(self, mode: Mode):
        self.mode = mode
        self.on_mode_change()

    def on_mode_change(self):
        (k,best_dist) = self.mapa.shortest_route

        if self.mode == Mode.VOLTA:
            self.update_dist(self.visited[-1], self.visited[0])
            self.tot = self.distance_traveled
            self.distance_discovered.append(self.distance_traveled)
            if self.distance_traveled < best_dist:
                self.mapa.shortest_route = (list(self.visited), self.distance_traveled)
            if len(self.visited) > 2:
                i = random.randint(2, len(self.visited))
                j = random.randint(i, len(self.visited))
                ponto = self.visited.pop(i - 1)
                self.visited.insert(j - 1, ponto)

            self.visited.append(self.visited[0])
        self.distance_traveled = 0

    def update_dist(self, origem, destino):
        p2 = self.mapa.pontos[destino]
        p1 = self.mapa.pontos[origem]
        self.distance_traveled += distancia(p1, p2)


