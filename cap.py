import heapq
import itertools

from event import Evento


class CAP:
    """
    Chain of pending events (cadeia de acontecimentos pendentes),
    ordered by the instant of each event. Implemented with a heap.
    Methods
    -------
    adicionar(e)
    proximo()
    tempo_proximo()
    vazia()
    """

    def __init__(self):
        self._heap = []
        self._contador = itertools.count()


    def adicionar(self, e: Evento):
        heapq.heappush(self._heap, (e.tempo, next(self._contador), e))

    def proximo(self) -> Evento:
        return heapq.heappop(self._heap)[2]

    def tempo_proximo(self) -> float:
        return self._heap[0][0]

    def vazia(self) -> bool:
        return len(self._heap) == 0