from ponto import Ponto


QFer = 0

class Feromona:

    def __init__(self):
        self.visited_routes = {}

    def F(self, p1, p2):
        key = (p1, p2)
        return self.visited_routes.get(key, QFer)

    def add_route(self, p1: Ponto, p2: Ponto, feromone):
        key = (p1, p2)

        self.visited_routes[key] = self.visited_routes.get(key, QFer) + feromone

    def calc_feromona(self, route):
        pass