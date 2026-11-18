from mapa import Mapa
from ponto import Ponto
from random import random

def gerar_mapa(n):
    pontos = []
    for i in range(n):
        x = random() * 10
        y = random() * 10
        p = Ponto(x,y)
        pontos = pontos + [p]
    return Mapa(pontos)

mapa3 = gerar_mapa(3)
mapa5 = gerar_mapa(5)
mapa10 = gerar_mapa(10)











