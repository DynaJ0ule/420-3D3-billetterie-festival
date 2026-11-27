from data.journee import Journee

class Festival:
    def __init__(self, nom:str, journees: list[Journee]):
        self.nom = nom
        self.journees = journees