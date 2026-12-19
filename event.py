class Evento:
    """
    Pending event of the simulation.
    Attributes
    ----------
    tempo: float
    Instant at which the event happens.
    tipo: str
    "movimento" or "evaporacao".
    formiga: Formiga | None
    Ant that moves (only for "movimento" events).
    """

    def __init__(self, tempo: float, tipo: str, formiga=None):
        self.tempo = tempo
        self.tipo = tipo
        self.formiga = formiga
