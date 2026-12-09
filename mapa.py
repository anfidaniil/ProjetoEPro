from typing import List

from ponto import Ponto

from math import inf

class Mapa:

    def __init__(self, pontos: List[Ponto]):
        self.pontos = {}
        self.last_id = 0
        self.shortest_route = (None, inf)
        for p in pontos:
            self.pontos[self.last_id] = p
            self.last_id += 1

    def add_point(self, p: Ponto):
        if p in self.pontos:
            print(f"Point  {(p.x, p.y)} already exists")
            return
        self.pontos[self.last_id] = p
        self.last_id += 1



