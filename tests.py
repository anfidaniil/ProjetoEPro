from math import inf
from typing import List, Tuple

from feromona import Feromona
from formigas import Formiga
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

def test_time_dependance(mapa:Mapa, maxTemp: int, step: int) -> List[float|int]:
    simResults = []

    formigas, feromona = iniciacao(
        mapa=mapa,
        numero_formigas=20,
        qfer=100,
        evap=1
    )

    t = step
    while t <= maxTemp:
        simResults.append(
            (
                t,
                sim(
                    formigas=formigas,
                    mapa=mapa,
                    feromona=feromona,
                    temp=step
                )
            )
        )
        t += step

    return simResults

def comparar_resultados(mapa: Mapa):
    sFB = datetime.now()

    trueShortest = forca_bruta(mapa=mapa)
    eFB = datetime.now()

    fbTime = eFB - sFB

    sSim = datetime.now()
    formigas, feromona = iniciacao(
        mapa = mapa,
        numero_formigas=10,
        qfer= 100,
        evap = 1
    )
    simRes = sim(
        formigas=formigas,
        mapa = mapa,
        feromona = feromona,
        temp = 100
    )

    eSim = datetime.now()
    timeSim = eSim - sSim

    return trueShortest, fbTime, simRes, timeSim

def gen_comparisons(mapa: Mapa):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    tdrData, timeSeries = timeDependanceTest(
        mapa = mapa,
        optimalDist=optimalDist,
        maxTemp = 5000,
        step = 25
    )

    for epoch in range(2):
        mapa.shortest_route = (None, inf)
        tdrDataNew, _ = timeDependanceTest(
            mapa=mapa,
            optimalDist=optimalDist,
            maxTemp=5000,
            step=25
        )

        for i in range(len(tdrDataNew)):
            tdrData[i] += tdrDataNew[i]

    for i in range(len(tdrData)):
        tdrData[i] /= 3

    pyplot.title("(SimPath - OptimalPath) in function of Time")
    pyplot.plot(timeSeries, tdrData, "ro")
    pyplot.show()
    e = datetime.now()

    print(e - s)

def timeDependanceTest(mapa: Mapa, optimalDist: float|int, maxTemp: int, step:int):
    tdr = test_time_dependance(mapa, maxTemp, step)
    tdrData = []
    timeSeries = []
    for r in tdr:
        tdrData.append(r[1][1] - optimalDist)
        timeSeries.append(r[0])

    return tdrData, timeSeries


def print_comparison_result(mapa:Mapa):
    res = comparar_resultados(mapa)

    print("Resultado correto: ")
    print(res[0])
    print(res[1])

    print("Resultado da simulação: ")
    print(res[2])
    print(res[3])

mapa3 = gerar_mapa(3)
mapa5 = gerar_mapa(5)
mapa7 = gerar_mapa(7)
mapa10 = gerar_mapa(10)

# print_comparison_result(mapa10)
gen_comparisons(mapa10)
