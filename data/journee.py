from data.spectacle import Spectacle

class Journee:
    def __init__(self, nom:str, spectacles: list[Spectacle]):
        self.nom = nom
        self.spectacles = spectacles