from feromona import Feromona
from formigas import Formiga
from main import sim
from mapa import Mapa
from ponto import Ponto
from random import random
from path_finder import forca_bruta
from datetime import datetime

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
mapa7 = gerar_mapa(7)
mapa10 = gerar_mapa(10)


s = datetime.now()
feromona = Feromona(mapa5)
formigas = [Formiga(mapa5, feromona) for _ in range(100)]
print(sim(formigas, mapa5, feromona, 1000*9))
e=datetime.now()

print(e-s)

s = datetime.now()

print(forca_bruta(mapa5))
e=datetime.now()

print(e-s)

# s = datetime.now()
# print(forca_bruta(mapa7))
# e=datetime.now()
#
# print(e-s)
#
# s = datetime.now()
# print(forca_bruta(mapa10))
# e=datetime.now()
#
# print(e-s)











