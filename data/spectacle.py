class Spectacle :
    def __init__(self, nom: str, scene, heure: str, categorie: str, places: int, prix_base: float, statut = "disponible"):
        self.nom = nom
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut
    
    def __repr__(self):
        return f"Spectacle('{self.nom}' - présenté sur {self.scene} à {self.heure} | statut={self.statut})"

    def __eq__(self, other):
        if isinstance(other, Spectacle):
            return self.nom == other.nom and self.heure == other.heure
        return False