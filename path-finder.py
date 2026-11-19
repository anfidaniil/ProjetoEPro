from itertools import permutations
import time
from main import sim
from mapa import Mapa
from ponto import Ponto

def forca_bruta(mapa):
    inicio = time.time()



    def minimo(lista):
        m = lista[0]
        for j in lista:
            if j<m:
                m = j
        return m
