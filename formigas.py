import math
import random
from random import choice
from typing import List, Tuple
from feromona import Feromona, QFer
from mapa import Mapa
from modes import Mode
from ponto import Ponto


class Formiga:

    def __init__(self, mapa: Mapa, feromona: Feromona):
        self.mapa = mapa
        self.feromona = feromona

        self.visited = []
        self.not_visited = list(self.mapa.pontos.keys())

        ponto_inicial = self.choose_next_point()
        assert(ponto_inicial != -1)
        self.visited.append(ponto_inicial)
        self.not_visited.remove(ponto_inicial)

        self.distance_traveled = 0
        self.mode = Mode.IDA

    def define_probs(self):
        probs = []
        dists = []
        ponto_atual = self.visited[-1]
        p1 = self.mapa.pontos[ponto_atual]
        for ponto_candidato in self.not_visited:
            p2 = self.mapa.pontos[ponto_candidato]
            dist = self.calc_dist(p1, p2)
            assert(dist != 0)

            probs.append(self.feromona.F(ponto_atual, ponto_candidato) / dist)
            dists.append(dist)

        soma_probs = sum(probs)/sum(dists)
        assert(soma_probs != 0)

        probs = list(map(lambda x: x/soma_probs, probs))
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

        return -1

    def move(self):
        new_pos = self.choose_next_point()
        if new_pos == -1: return

        self.update_dist(new_pos)
        self.visited.append(new_pos)
        self.not_visited.remove(new_pos)

    def volta(self):
        if not self.visited:
            self.change_mode(Mode.IDA)
            return
        ponto = self.visited[-1]
        self.feromona.add_route(ponto,self.visited[-2],QFer)
        self.visited.remove(ponto)
        self.not_visited.append(ponto)

    def change_mode(self, mode: Mode):
        self.mode = mode
        self.on_mode_change()

    def on_mode_change(self):
        (i,best_dist) = self.mapa.shortest_route
        if self.distance_traveled < best_dist:
            self.mapa.shortest_route = self.distance_traveled
        if self.mode == Mode.VOLTA:
            #need to mix up according to the requirements but not sure how to do that
            self.distance_traveled = 0

    def update_dist(self, destino):
        p2 = self.mapa.pontos[destino]
        p1 = self.mapa.pontos[self.visited[-1]]

        self.distance_traveled += self.calc_dist(p1, p2)

    def calc_dist(self, p1: Ponto, p2: Ponto):
        return math.sqrt(p1.x*p2.x + p1.y*p2.y)


