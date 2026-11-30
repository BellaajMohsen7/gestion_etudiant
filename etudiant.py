class Etudiant:
    def __init__(self, nom, matricule):
        self.nom = nom
        self.matricule = matricule

    def __str__(self):
        return f"Etudiant({self.nom}, matricule={self.matricule})"
    
class GestionEtudiants:
    def __init__(self):
        self.etudiants = []

    def ajouter_etudiant(self, etudiant):
        self.etudiants.append(etudiant)