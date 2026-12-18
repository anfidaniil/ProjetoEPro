from math import inf, isclose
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
        numero_formigas=len(mapa.pontos.keys()),
        qfer=100,
        perc=0.5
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
                    temp=step,
                    mov = 10,
                    evap = 20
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
        numero_formigas=len(mapa.pontos.keys()),
        qfer= 1,
        perc = 0.5,
        alpha= 1,
        beta = 1
    )
    simRes = sim(
        formigas=formigas,
        mapa = mapa,
        feromona = feromona,
        temp = 10000,
        mov = 10,
        evap = 20
    )

    eSim = datetime.now()
    timeSim = eSim - sSim

    return trueShortest, fbTime, simRes, timeSim

def gen_TimeDependanceGraph(mapa: Mapa, maxTemp:int = 5000, step: int = 25, numColonies: int = 25):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    tdrData, timeSeries = timeDependanceTest(
        mapa = mapa,
        optimalDist=optimalDist,
        maxTemp = maxTemp,
        step = step
    )
    epochs = numColonies - 1
    for epoch in range(epochs):
        mapa.shortest_route = (None, inf)
        tdrDataNew, _ = timeDependanceTest(
            mapa=mapa,
            optimalDist=optimalDist,
            maxTemp=maxTemp,
            step=step
        )

        for i in range(len(tdrDataNew)):
            tdrData[i] += tdrDataNew[i]

    for i in range(len(tdrData)):
        tdrData[i] /= epochs + 1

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

def getMinTempToOptimal(mapa: Mapa, optimalDist: float|int, maxTemp: int, step:int, colonySize: int):
    formigas, feromona = iniciacao(
        mapa=mapa,
        numero_formigas=colonySize,
        qfer=100,
        evap=1
    )

    t = step
    while t <= maxTemp:
        path, res = sim(
            formigas=formigas,
            mapa=mapa,
            feromona=feromona,
            temp=step
        )

        if isclose(res, optimalDist):
            return t
        t += step

    return t

def populationDependanceTest(mapa: Mapa, optimalDist: float|int, maxTemp: int, step:int, colonies: List[int], epochs: int = 10):
    res = []

    for cs in colonies:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa = mapa,
                                     optimalDist=optimalDist,
                                     maxTemp = maxTemp,
                                     step = step,
                                     colonySize=cs)
        t /= epochs
        res.append(t)

    return res, colonies

def gen_PopulationDependanceGraph(mapa:Mapa, colonies: List[int], maxTemp:int = 5000, step:int = 25, epochs: int = 10):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, colonies = populationDependanceTest(mapa = mapa, optimalDist=optimalDist, maxTemp = maxTemp, step = step, colonies=colonies, epochs=epochs)

    pyplot.title("Time Taken / Population Size")
    pyplot.plot(colonies, temps, "ro")
    pyplot.show()
    e = datetime.now()

    print(e-s)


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
mapa13 = gerar_mapa(13)

"""
print_comparison_result()
A couple of simulations done:

mapa10, qFer = 100, numFormigas = 20, temp = 1000:
Resultado correto: 
((3, 9, 0, 6, 7, 1, 5, 2, 8, 4), 25.585914093699998)
0:00:10.839413
Resultado da simulação: 
([4, 8, 2, 5, 1, 7, 6, 0, 9, 3], 25.5859140937)
0:00:00.038095

Resultado correto: 
((1, 2, 4, 7, 3, 8, 0, 9, 5, 6), 20.152977614900003)
0:00:10.999650
Resultado da simulação: 
([8, 1, 2, 4, 7, 3, 0, 9, 5, 6], 23.288671698500004)
0:00:00.036278
In this simulation, the temp was insufficient to find the correct result, but even then, 
the calculation of this path only took 0.04s while the brute force solution took 11s

temp = 10000:

Resultado correto: 
((6, 5, 2, 1, 9, 4, 8, 3, 0, 7), 25.332097683799997)
0:00:10.671940
Resultado da simulação: 
([7, 0, 3, 8, 4, 9, 1, 2, 5, 6], 25.3320976838)
0:00:00.363598

Resultado correto: 
((0, 9, 2, 3, 8, 5, 4, 7, 1, 6), 25.1613686727)
0:00:10.862573
Resultado da simulação: 
([0, 9, 2, 3, 8, 5, 4, 7, 1, 6], 25.1613686727)
0:00:00.366047


The common occurence in those simmulations is their time efficiency. 
The simulation takes orders of magnitude less time to arrive at the optimal solution.
"""
print_comparison_result(mapa10)
mapa10.shortest_route = (None, inf)
"""
gen_TimeDependanceGraph()
takes 8 minutes to run for mapa10, numColonies = 10, maxTemp = 5000, step = 25

Averages out the result among numColonies different colonies

For the colony of 2*numPoints ants:

For mapa3: finds by epoch 55 +- 55
For mapa5: finds by epoch 550 +- 100
For mapa7: finds by epoch 2000 +- 500
For mapa10: finds by epoch 10000 +- 5000
"""
gen_TimeDependanceGraph(mapa = mapa10,
                        maxTemp = 15000,
                        step = 50,
                        numColonies=10)

"""
gen_PopulationDependanceGraph()

Quite a fast function, for the map10 takes around 2 minutes to run

As expected, the average time drops with the increase in colony size, since two variables can be looked as one.
it is approximately the same as for one ant to run during time = Temp*NumAnts

The number of ants should in theory be at least the same as the number of points of the map, to eliminate situations when 
no ant is set on the optimal starting point.
"""
# gen_PopulationDependanceGraph(mapa = mapa10,
#                               colonies=[1, 5, 10, 15, 20, 25],
#                               maxTemp=15000,
#                               step = 50,
#                               epochs=25)
#

