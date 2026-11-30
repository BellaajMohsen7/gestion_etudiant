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
    
    def supprimer_etudiant(self, matricule):
            self.etudiants = [e for e in self.etudiants if e.matricule != matricule]
    
    def afficher_etudiants(self):
        for etudiant in self.etudiants:
            print(etudiant)