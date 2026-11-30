from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    afficher_message()
    etudiant = Etudiant("Alice", "E001")
    note = Note("Python", 16)
    print(etudiant)
    print(note)