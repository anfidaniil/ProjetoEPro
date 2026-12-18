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
        Adds the point into self.pontos if it didn't exist, otherwise prints "Point already exists"
    """

    def __init__(self, pontos: List[Ponto]):
        self.pontos = {}
        self.last_id = 0
        self.shortest_route = (None, inf)

        for p in pontos:
            self.add_point(p)

    def add_point(self, p: Ponto):
        """
        Adds the point into self.pontos if it didn't exist, otherwise prints "Point already exists"

        :param p: Ponto
        :return: None
        """
        for q in self.pontos.values():
            if (q.x, q.y) == (p.x, p.y):
                print(f"Point {(p.x, p.y)} already exists")
                return

        self.pontos[self.last_id] = p
        self.last_id += 1



