from typing import List

from ponto import Ponto

class Mapa:

    def __init__(self, pontos: List[Ponto]):
        self.pontos = pontos

    def add_point(self, p: Ponto):
        if p in self.pontos:
            print(f"Point  {(p.x, p.y)} already exists")
            return
        self.pontos.append(p)



