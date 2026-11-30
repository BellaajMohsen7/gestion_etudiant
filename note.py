class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"Note({self.matiere}: {self.valeur}/20)"
    
class GestionNotes:
    def __init__(self):
        self.notes = []

    def ajouter_note(self, note):
        self.notes.append(note)
    def afficher_notes(self):
        for note in self.notes:
            print(note)
    def calculer_moyenne(self):
        if not self.notes:
            return 0.0
        return sum(note.valeur for note in self.notes) / len(self.notes)