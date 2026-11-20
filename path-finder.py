import math
from itertools import permutations
import time
from main import sim
from mapa import Mapa
from ponto import Ponto

def inicio(mapa):
    inicio = time.time()

def permutacoes(lista):
    res=[[]]
    for x in lista:
        nres=[]
        for u in res:
            for i in range(len(u)+1):
                novo=u[:]
                novo.insert(i,x)
                nres+=[novo]
        res=nres
    return res

def distancia(mapaN):
    print(1)
    t=0
    for i in range(len(mapaN)-1):
        t=t+math.sqrt((mapaN[i+1][1]-mapaN[i][1])**2+(mapaN[i+1][2]-mapaN[i][2])**2)
    return t

def minimo(lista):
    m = lista[0]
    for j in lista:
        if j<m:
            m = j
    return m

def forca_bruta(mapaN):
    L=permutacoes(mapaN)
    S=[]
    for i in range(len(L)):
        S=S+[distancia(L[i])]
    return minimo(S)
