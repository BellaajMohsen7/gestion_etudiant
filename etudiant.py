class Etudiant:
    def __init__(self, nom, matricule):
        self.nom = nom
        self.matricule = matricule

    def __str__(self):
        return f"Etudiant({self.nom}, matricule={self.matricule})"