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
        qfer=1,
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
                    mov = 1,
                    evap = 1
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
        mov = 1,
        evap = 1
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

def getMinTempToOptimal(
        mapa: Mapa,
        optimalDist: float|int,
        maxTemp: int = 10000,
        step:int = 25,
        colonySize: int = 25,
        mov: int = 1,
        evap: int = 1,
        qfer:int|float = 1,
        perc:int|float = 0.5,
        alpha:int|float = 1,
        beta: int|float = 1

):
    formigas, feromona = iniciacao(
        mapa=mapa,
        numero_formigas=colonySize,
        qfer=qfer,
        perc=perc,
        alpha=alpha,
        beta = beta
    )

    t = step
    while t <= maxTemp:
        path, res = sim(
            formigas=formigas,
            mapa=mapa,
            feromona=feromona,
            temp=step,
            mov = mov,
            evap = evap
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


def alpha_dependance_test(mapa: Mapa,
                          optimalDist: float|int,
                          maxTemp:int,
                          step: int,
                          alphas: List[int|float],
                          epochs: int
                          ):
    res = []

    for a in alphas:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa=mapa,
                                     optimalDist=optimalDist,
                                     maxTemp=maxTemp,
                                     step=step,
                                     alpha = a
                                     )
        t /= epochs
        res.append(t)

    return res, alphas

def gen_alpha_dependance_graph(mapa:Mapa, alphas: List[int|float], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, alphas = alpha_dependance_test(mapa=mapa, optimalDist=optimalDist, maxTemp=maxTemp, step=step,
                                               epochs=epochs, alphas = alphas)

    pyplot.title("Time Taken / Alpha")
    pyplot.plot(alphas, temps, "ro")
    pyplot.show()
    e = datetime.now()

    print(e - s)


def beta_dependance_test(mapa: Mapa,
                          optimalDist: float|int,
                          maxTemp:int,
                          step: int,
                          betas: List[int|float],
                          epochs: int
                          ):
    res = []

    for b in betas:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa=mapa,
                                     optimalDist=optimalDist,
                                     maxTemp=maxTemp,
                                     step=step,
                                     beta = b
                                     )
        t /= epochs
        res.append(t)

    return res, betas

def gen_beta_dependance_graph(mapa:Mapa, betas: List[int|float], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, betas = beta_dependance_test(mapa=mapa, optimalDist=optimalDist, maxTemp=maxTemp, step=step,
                                               epochs=epochs, betas = betas)

    pyplot.title("Time Taken / Beta")
    pyplot.plot(betas, temps, "bo")
    pyplot.show()
    e = datetime.now()

    print(e - s)


def perc_dependence_test(mapa:Mapa, optimalDist: float|int, percs:List[float|int], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    res = []

    for p in percs:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa=mapa,
                                     optimalDist=optimalDist,
                                     maxTemp=maxTemp,
                                     step=step,
                                     perc = p
                                     )
        t /= epochs
        res.append(t)

    return res, percs

def gen_perc_dependence_graph(mapa:Mapa, percs:List[float|int], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, betas = perc_dependence_test(mapa=mapa, optimalDist=optimalDist, maxTemp=maxTemp, step=step,
                                               epochs=epochs, percs=percs)

    pyplot.title("Time Taken / Perc")
    pyplot.plot(betas, temps, "bo")
    pyplot.show()
    e = datetime.now()

    print(e - s)


def cadencia_dependence_test(mapa:Mapa, optimalDist: float|int, cadences:List[int], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    res = []

    for c in cadences:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa=mapa,
                                     optimalDist=optimalDist,
                                     maxTemp=maxTemp,
                                     step=step,
                                     evap = c
                                     )
        t /= epochs
        res.append(t)

    return res, cadences


def gen_cadences_dependence_graph(mapa: Mapa, cadencias: List[int], maxTemp: int = 10000, step: int = 25,
                              epochs: int = 100):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, betas = cadencia_dependence_test(mapa=mapa, optimalDist=optimalDist, maxTemp=maxTemp, step=step,
                                        epochs=epochs, cadences = cadencias)

    pyplot.title("Time Taken / (Evap/Mov)")
    pyplot.plot(betas, temps, "bo")
    pyplot.show()
    e = datetime.now()

    print(e - s)


def gFerInit_dependence_test(mapa:Mapa, optimalDist: float|int, qfers:List[int|float], maxTemp:int = 10000, step: int = 25, epochs:int = 50):
    res = []

    for qfer in qfers:
        t = 0
        for epoch in range(epochs):
            mapa.shortest_route = (None, inf)
            t += getMinTempToOptimal(mapa=mapa,
                                     optimalDist=optimalDist,
                                     maxTemp=maxTemp,
                                     step=step,
                                     qfer=qfer
                                     )
        t /= epochs
        res.append(t)

    return res, qfers


def gen_qFerInit_dependence_graph(mapa: Mapa, qfers: List[int|float], maxTemp: int = 10000, step: int = 25,
                              epochs: int = 50):
    s = datetime.now()
    optimalDist = forca_bruta(mapa)[1]
    temps, betas = gFerInit_dependence_test(mapa=mapa, optimalDist=optimalDist, maxTemp=maxTemp, step=step,
                                        epochs=epochs, qfers=qfers)

    pyplot.title("Time Taken / QFer Init")
    pyplot.plot(betas, temps, "bo")
    pyplot.show()
    e = datetime.now()

    print(e - s)


"""
print_comparison_result()
A couple of simulations done:

mapa10, qFer = 100, numFormigas = 20, temp = 1000:
Resultado correto: 
((0, 5, 4, 6, 8, 2, 3, 7, 1, 9), 26.734710601499998)
0:00:01.854691
Resultado da simulação: 
([3, 2, 8, 6, 4, 5, 0, 9, 1, 7], 26.734710601499998)
0:00:00.045839


Resultado correto: 
((0, 4, 2, 9, 3, 1, 8, 5, 6, 7), 24.4256393644)
0:00:01.854036
Resultado da simulação: 
([3, 9, 4, 0, 2, 7, 6, 5, 8, 1], 24.6588927672)
0:00:00.044353

In this simulation, the temp was insufficient to find the correct result, but even then, 
the calculation of this path only took 0.04s while the brute force solution took 11s

temp = 10000:

((0, 8, 2, 9, 3, 5, 1, 4, 7, 6), 30.1257309947)
0:00:01.772829
Resultado da simulação: 
([7, 4, 1, 5, 3, 9, 2, 8, 0, 6], 30.125730994699996)
0:00:00.451858

Resultado correto: 
((0, 2, 1, 9, 4, 8, 5, 7, 3, 6), 25.9911199037)
0:00:01.765459
Resultado da simulação: 
([7, 3, 6, 0, 2, 1, 9, 4, 8, 5], 25.9911199037)
0:00:00.452368


The common occurence in those simmulations is their time efficiency. 
The simulation takes orders of magnitude less time to arrive at the optimal solution.
"""
print_comparison_result(mapa10)
mapa10.shortest_route = (None, inf)
"""
gen_TimeDependanceGraph()
takes 40 seconds to run for mapa10, numColonies = 30, maxTemp = 15000, step = 25

Averages out the result among numColonies different colonies

For the colony of 2*numPoints ants:

For mapa3: finds by epoch 55 +- 55
For mapa5: finds by epoch 550 +- 100
For mapa7: finds by epoch 2000 +- 500
For mapa10: finds by epoch 10000 +- 5000
"""
# gen_TimeDependanceGraph(mapa = mapa10,
#                         maxTemp = 15000,
#                         step = 25,
#                         numColonies=30)

"""
gen_PopulationDependanceGraph()

For the map10 takes around 1 minute to run

As expected, the average time drops with the increase in colony size, since two variables can be looked as one.
it is approximately the same as for one ant to run during time = Temp*NumAnts

The number of ants should in theory be at least the same as the number of points of the map, to eliminate situations when 
no ant is set on the optimal starting point.
"""
# gen_PopulationDependanceGraph(mapa = mapa7,
#                               colonies=[1, 5, 10, 15, 20, 25],
#                               maxTemp=15000,
#                               step = 50,
#                               epochs=25)
#
#
# gen_alpha_dependance_graph(mapa = mapa10,
#                            alphas = [x*0.1 for x in range(20)])

# gen_beta_dependance_graph(mapa = mapa10,
#                            betas = [x*0.1 for x in range(20)])

# gen_perc_dependence_graph(mapa = mapa10,
#                           percs=[0.1*x for x in range(10)])

# gen_cadences_dependence_graph(mapa = mapa10,
#                           cadencias=[x for x in range(1, 10)])
#
# gen_qFerInit_dependence_graph(mapa = mapa10,
#                           qfers=[x*0.1 for x in range(1, 10)])