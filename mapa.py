from typing import List

from ponto import Ponto

from math import inf

class Mapa:
    """
    Attributes
    ----------
    pontos: Dict[int, Ponto]
    Stores all the points used in the Map
    shortest_route: Tuple[List[int], int]
    Where the first element is the route in dictionary keys representation,
    and the second element is the distance of that route
    Methods
    -------
    add_point(p)
    Adds the point into self.pontos if it didn't exist, otherwise prints "Point already
    exists"
    ponto(k), chaves(), num_pontos()
    Selectors
    melhor_percurso(), atualizar_melhor(percurso, dist), reiniciar_melhor()
    Selectors / modifiers of the shortest route found
    """


    def __init__(self, pontos: List[Ponto]):
        self.pontos = {}
        self.last_id = 0
        self.shortest_route = (None, inf)
        for p in pontos:
            self.add_point(p)

    def add_point(self, p: Ponto):
        for q in self.pontos.values():
            if (q.x, q.y) == (p.x, p.y):
                print(f"Point {(p.x, p.y)} already exists")
                return

        self.pontos[self.last_id] = p
        self.last_id += 1

    def ponto(self, k: int) -> Ponto:
        return self.pontos[k]

    def chaves(self) -> List[int]:
        return list(self.pontos.keys())

    def num_pontos(self) -> int:
        return len(self.pontos)

    def melhor_percurso(self):
        return self.shortest_route

    # --- modificadores ---
    def atualizar_melhor(self, percurso: List[int], dist: float):
        if dist < self.shortest_route[1]:
            self.shortest_route = (list(percurso), dist)

    def reiniciar_melhor(self):
        self.shortest_route = (None, inf)



