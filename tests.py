from main import sim, iniciacao
from mapa import Mapa
from ponto import Ponto
from random import random
from path_finder import forca_bruta
from datetime import datetime
from matplotlib import pyplot

def gerar_mapa(n):
    pontos = []
    for i in range(n):
        x = random() * 10
        y = random() * 10
        p = Ponto(x,y)
        pontos = pontos + [p]
    return Mapa(pontos)

def comparar_resultados(mapa: Mapa):
    sSim = datetime.now()
    formigas, feromona = iniciacao(
        mapa = mapa,
        numero_formigas=10,
        qfer=100,
        evap = 1
    )
    simRes, distances = sim(
        formigas=formigas,
        mapa = mapa,
        feromona = feromona,
        temp = 10000
    )

    eSim = datetime.now()
    timeSim = eSim - sSim

    sFB = datetime.now()

    trueShortest = forca_bruta(mapa = mapa)
    eFB = datetime.now()

    fbTime = eFB - sFB

    return trueShortest, fbTime, simRes, timeSim, distances

def print_comparison_result(mapa:Mapa):
    res = comparar_resultados(mapa)

    print("Resultado correto: ")
    print(res[0])
    print(res[1])

    print("Resultado da simulação: ")
    print(res[2])
    print(res[3])

    print(len(res[4][0]))
    diff = res[4][0]

    for i in range(1, len(res[4])):
        for j in range(len(res[4][0])):
            diff[j] = (diff[j] + res[4][i][j])/2

    pyplot.plot(diff, "bo", markersize = 4)
    # pyplot.plot(res[4][1], "ro", markersize = 4)
    # pyplot.plot(res[4][2], "go", markersize=4)
    pyplot.show()



mapa3 = gerar_mapa(3)
mapa5 = gerar_mapa(5)
mapa7 = gerar_mapa(7)
mapa10 = gerar_mapa(10)

print_comparison_result(mapa5)
