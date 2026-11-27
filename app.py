from flask import Flask, render_template, request
from data.festival import Festival
from data.journee import Journee
from data.spectacle import Spectacle

app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.
etoiles_du_nord = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0)
DJ_Soleil = Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0)
trio_harmonie = Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0)
vendredi = Journee("Vendredi", [etoiles_du_nord, DJ_Soleil, trio_harmonie])

voix_du_fleuve = Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0)
quatuor_montreal = Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0)
rythmes_du_monde = Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0)
samedi = Journee("Samedi", [voix_du_fleuve, quatuor_montreal, rythmes_du_monde])

grand_finale = Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0)
jazz_fusion_session = Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0)
acoustic_corner = Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0)
dimanche = Journee("Dimanche", [grand_finale, jazz_fusion_session, acoustic_corner])

festival_montreal_en_fete = Festival("Festival Montréal en Fête", [vendredi, samedi, dimanche])

FESTIVAL = {
    "nom": "Festival Montréal en Fête",
    "journees": [
        {
            "nom": "Vendredi",
            "spectacles": [
                {"nom": "Les Étoiles du Nord",  "scene": "Grande Scène",   "heure": "19h00", "categorie": "pop",      "places": 5, "prix_base": 45.0, "statut": "disponible"},
                {"nom": "DJ Soleil",             "scene": "Grande Scène",   "heure": "22h00", "categorie": "électro",  "places": 5, "prix_base": 40.0, "statut": "disponible"},
                {"nom": "Trio Harmonie",         "scene": "Scène Jazz",     "heure": "18h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Samedi",
            "spectacles": [
                {"nom": "Voix du Fleuve",        "scene": "Grande Scène",   "heure": "20h00", "categorie": "folk",     "places": 5, "prix_base": 50.0, "statut": "disponible"},
                {"nom": "Quatuor Montréal",      "scene": "Scène Classique","heure": "17h00", "categorie": "classique","places": 4, "prix_base": 55.0, "statut": "disponible"},
                {"nom": "Rythmes du Monde",      "scene": "Scène Jazz",     "heure": "21h00", "categorie": "world",    "places": 3, "prix_base": 38.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Dimanche",
            "spectacles": [
                {"nom": "Grand Finale",          "scene": "Grande Scène",   "heure": "21h00", "categorie": "pop",      "places": 5, "prix_base": 60.0, "statut": "disponible"},
                {"nom": "Jazz Fusion Session",   "scene": "Scène Jazz",     "heure": "16h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
                {"nom": "Acoustic Corner",       "scene": "Scène Émergence","heure": "14h00", "categorie": "folk",     "places": 2, "prix_base": 25.0, "statut": "disponible"},
            ]
        },
    ]
}


@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")
    # Construction du programme par jour (par défaut, avant la story 2)
    programme = {j.nom: j.Spectacle for j in festival_montreal_en_fete.journees}
    return render_template("accueil.html", festival=festival_montreal_en_fete, programme=programme, tri=tri)


if __name__ == "__main__":
    app.run(debug=True)