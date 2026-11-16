import math
from typing import List, Tuple

from modes import Mode
from ponto import Ponto


class Formiga:

    def __init__(self, i_pos):
        self.pos = i_pos
        self.route = [i_pos]
        self.distance_traveled = 0
        self.mode = Mode.IDA

    def choose_next_point(self):
        pass

    def move(self, new_pos: Ponto):
        self.distance_traveled += self.calc_dist(self.pos, new_pos)
        self.pos = new_pos
        self.route.append(new_pos)


    def change_mode(self, mode: Mode):
        self.mode = mode
        self.on_mode_change()

    def on_mode_change(self):
        pass

    def calc_dist(self, p1: Ponto, p2: Ponto):
        return math.sqrt(p1.x*p2.x + p1.y*p2.y)


