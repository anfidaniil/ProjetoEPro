import math
from random import choice
from typing import List, Tuple

from mapa import Mapa
from modes import Mode
from ponto import Ponto


class Formiga:

    def __init__(self, mapa: Mapa):
        self.mapa = mapa

        self.visited = []
        self.not_visited = list(self.mapa.pontos.keys())

        i = self.choose_next_point()
        assert(i != -1)
        self.visited.append(i)
        self.not_visited.remove(i)

        self.distance_traveled = 0
        self.mode = Mode.IDA

    def choose_next_point(self) -> int:
        if not self.not_visited:
            self.change_mode(Mode.VOLTA)
            return -1

        #Requires the implementation of the actual probability function
        i = choice(self.not_visited)
        return i

    def move(self):
        new_pos = self.choose_next_point()
        if new_pos == -1: return

        self.update_dist(new_pos)
        self.visited.append(new_pos)
        self.not_visited.remove(new_pos)

    def change_mode(self, mode: Mode):
        self.mode = mode
        self.on_mode_change()

    def on_mode_change(self):
        pass

    def update_dist(self, i):
        p2 = self.mapa.pontos[i]
        p1 = self.mapa.pontos[self.visited[-1]]

        self.distance_traveled += self.calc_dist(p1, p2)

    def calc_dist(self, p1: Ponto, p2: Ponto):
        return math.sqrt(p1.x*p2.x + p1.y*p2.y)


