import pandas as pd
# Classe  Personne


class Personne:
    compteur = 0

    def __init__(self, nom="", prenom="", age=0, adresse="", telephone=""):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.adresse = adresse
        self.telephone = telephone
        Personne.compteur += 1

    def saisie(self):
        self.nom = input("Nom : ")
        self.prenom = input("Prénom : ")
        try:
            self.age = int(input("Âge : "))
        except ValueError:
            print("Erreur : l'âge doit être un nombre.")
            self.age = 0
        self.adresse = input("Adresse : ")
        self.telephone = input("Téléphone : ")

    def affichage(self):
        print(f"Nom : {self.nom}")
        print(f"Prénom : {self.prenom}")
        print(f"Âge : {self.age}")
        print(f"Adresse : {self.adresse}")
        print(f"Téléphone : {self.telephone}")


# Classe  Membre
class Membre(Personne):
    def __init__(self, nom="", prenom="", age=0, adresse="", telephone="", abonnement="", tarif=0.0):
        super().__init__(nom, prenom, age, adresse, telephone)
        self.abonnement = abonnement
        self.tarif = tarif

    def saisie(self):
        super().saisie()
        self.abonnement = input("Type d'abonnement : ")
        try:
            self.tarif = float(input("Tarif de l'abonnement : "))
        except ValueError:
            print("Erreur : le tarif doit être un nombre.")
            self.tarif = 0.0

    def affichage(self):
        super().affichage()
        print(f"Type d'abonnement : {self.abonnement}")
        print(f"Tarif de l'abonnement : {self.tarif}")


# Classe  Entraîneur
class Entraineur(Personne):
    def __init__(self, nom="", prenom="", age=0, adresse="", telephone="", specialite="", salaire=0.0):
        super().__init__(nom, prenom, age, adresse, telephone)
        self.specialite = specialite
        self.salaire = salaire

    def saisie(self):
        super().saisie()
        self.specialite = input("Spécialité (Yoga, Cardio, Musculation, etc.) : ")
        try:
            self.salaire = float(input("Salaire : "))
        except ValueError:
            print("Erreur : le salaire doit être un nombre.")
            self.salaire = 0.0

    def affichage(self):
        super().affichage()
        print(f"Spécialité : {self.specialite}")
        print(f"Salaire : {self.salaire}")


# Classe Activite
class Activite:
    def __init__(self, nom="", duree=0):
        self.nom = nom
        self.duree = duree

    def saisie(self):
        self.nom = input("Nom de l'activité : ")
        try:
            self.duree = int(input("Durée (en heures) : "))
        except ValueError:
            print("Erreur : la durée doit être un nombre entier.")
            self.duree = 0

    def affichage(self):
        print(f"Nom de l'activité : {self.nom}")
        print(f"Durée : {self.duree} heures")

# Classe Cours


class Cours(Activite):
    def __init__(self, nom="", duree=0, entraineur=None, type_cours="gratuit", date="", heure=""):
        super().__init__(nom, duree)
        self.entraineur = entraineur
        self.type_cours = type_cours
        self.date = date
        self.heure = heure
        self.participants = []

    def saisie(self):
        super().saisie()
        self.type_cours = input("Type du cours (gratuit/payant) : ")
        self.date = input("Date du cours (format JJ/MM/AAAA) : ")
        self.heure = input("Heure du cours (format HH:MM) : ")

    def ajouter_participant(self, membre):
        if membre not in self.participants:
            self.participants.append(membre)
            print(f"{membre.nom} {membre.prenom} a été inscrit au cours {self.nom}.")
        else:
            print(f"{membre.nom} {membre.prenom} est déjà inscrit à ce cours.")

    def affichage(self):
        super().affichage()
        print(f"Type du cours : {self.type_cours}")
        print(f"Date : {self.date}")
        print(f"Heure : {self.heure}")
        if self.entraineur:
            print(f"Entraîneur : {self.entraineur.nom} {self.entraineur.prenom}")
        print("Participants :")
        for participant in self.participants:
            print(f"- {participant.nom} {participant.prenom}")


class SalleDeSport:
    def __init__(self):
        self.membres = []
        self.entraineurs = []
        self.cours = []

    def ajouter_membre(self):
        print("\n--- Ajouter un nouveau membre ---")
        membre = Membre()
        membre.saisie()
        self.membres.append(membre)
        print("Membre ajouté avec succès !")

    def chercher_membre(self):
        print("\n--- Chercher un membre ---")
        nom = input("Donner le nom du membre : ")
        prenom = input("Donner le prénom du membre : ")
        for membre in self.membres:
            if membre.nom == nom and membre.prenom == prenom:
                print("Membre trouvé :")
                membre.affichage()
                return membre
        print("Membre introuvable.")
        return None

    def supprimer_membre(self):
        print("\n--- Supprimer un membre ---")
        membre_trouve = self.chercher_membre()
        if membre_trouve:
            self.membres.remove(membre_trouve)
            print("Membre supprimé avec succès !")
        else:
            print("Suppression annulée : membre introuvable.")

    def ajouter_entraineur(self):
        print("\n--- Ajouter un nouvel entraîneur ---")
        entraineur = Entraineur()
        entraineur.saisie()
        self.entraineurs.append(entraineur)
        print("Entraîneur ajouté avec succès !")

    def chercher_entraineur(self):
        print("\n--- Chercher un entraîneur ---")
        nom = input("Donner le nom de l'entraîneur : ")
        prenom = input("Donner le prénom de l'entraîneur : ")
        for entraineur in self.entraineurs:
            if entraineur.nom == nom and entraineur.prenom == prenom:
                print("Entraîneur trouvé :")
                entraineur.affichage()
                return entraineur
        print("Entraîneur introuvable.")
        return None

    def supprimer_entraineur(self):
        print("\n--- Supprimer un entraîneur ---")
        entraineur_trouve = self.chercher_entraineur()
        if entraineur_trouve:
            self.entraineurs.remove(entraineur_trouve)
            print("Entraîneur supprimé avec succès !")
        else:
            print("Suppression annulée : entraîneur introuvable.")

    def ajouter_cours(self):
        print("\n--- Ajouter un nouveau cours ---")
        cours = Cours()
        cours.saisie()
        if not self.entraineurs:
            print("Aucun entraîneur disponible. Le cours sera ajouté sans entraîneur.")
        else:
            print("Liste des entraîneurs disponibles :")
            for entraineur in self.entraineurs:
                print(f"- {entraineur.nom} {entraineur.prenom}")

            entraineur_trouve = self.chercher_entraineur()
            if entraineur_trouve:
                cours.entraineur = entraineur_trouve
                print("L'entraîneur a été associé au cours.")
            else:
                print("Aucun entraîneur associé au cours.")
        self.cours.append(cours)
        print("Cours ajouté avec succès !")
        ajouter_participants = True
        while ajouter_participants:
            print("\nSouhaitez-vous ajouter un participant à ce cours ?")
            reponse = input("Entrez 'o' pour continuer ou 'n' pour arrêter : ")
            if reponse.lower() == "o":
                membre = self.chercher_membre()
                if membre:
                    cours.ajouter_participant(membre)
            elif reponse.lower() == "n":
                ajouter_participants = False
                print("Fin de l'ajout des participants.")
            else:
                print("Réponse invalide. Veuillez entrer 'oui' ou 'non'.")

    def chercher_cours(self):
        print("\n--- Chercher un cours ---")
        nom_cours = input("Donner le nom du cours : ")
        for cours in self.cours:
            if cours.nom == nom_cours:
                print("Cours trouvé :")
                cours.affichage()
                return cours
        print("Cours introuvable.")
        return None

    def supprimer_cours(self):
        print("\n--- Supprimer un cours ---")
        cours_trouve = self.chercher_cours()
        if cours_trouve:
            self.cours.remove(cours_trouve)
            print("Cours supprimé avec succès !")
        else:
            print("Suppression annulée : cours introuvable.")

    def afficher_cours(self):
        print("\n--- Liste des cours ---")
        for cours in self.cours:
            cours.affichage()
            print("-" * 20)

    def afficher_cours_par_date(self):
        date_recherchee = input("Entrez la date (format JJ/MM/AAAA) : ")

        # Filtrer les cours correspondant à la date donnée
        cours_date = [
            {
                "Nom du cours": cours.nom,
                "Durée (heures)": cours.duree,
                "Type": cours.type_cours,
                "Heure": cours.heure,
                "Entraîneur": f"{cours.entraineur.nom} {cours.entraineur.prenom}" if cours.entraineur else "Aucun",
                "Participants": len(cours.participants),
            }
            for cours in self.cours if cours.date == date_recherchee
        ]

        # Vérifier si des cours ont été trouvés
        if cours_date:
            df = pd.DataFrame(cours_date)
            print("\nCours trouvés :\n")
            print(df)
        else:
            print(f"Aucun cours trouvé pour la date {date_recherchee}.")


# Programme principal
salle = SalleDeSport()
continuer = True
while continuer:
    print("\n--- Menu Principal ---")
    print("1. Ajouter un membre")
    print("2. Supprimer un membre")
    print("3. Chercher un membre")
    print("4. Ajouter un entraîneur")
    print("5. Supprimer un entraîneur")
    print("6. Chercher un entraîneur")
    print("7. Ajouter un cours")
    print("8. Supprimer un cours")
    print("9. Afficher les cours")
    print("10. Chercher un cours")
    print("11. Afficher cours date ")
    print("12. Quitter")
    choix = input("Entrez votre choix : ")
    if choix == "1":
        salle.ajouter_membre()
    elif choix == "2":
        salle.supprimer_membre()
    elif choix == "3":
        salle.chercher_membre()
    elif choix == "4":
        salle.ajouter_entraineur()
    elif choix == "5":
        salle.supprimer_entraineur()
    elif choix == "6":
        salle.chercher_entraineur()
    elif choix == "7":
        salle.ajouter_cours()
    elif choix == "8":
        salle.supprimer_cours()
    elif choix == "9":
        salle.afficher_cours()
    elif choix == "10":
        salle.chercher_cours()
    elif choix == "11":
        salle.afficher_cours_par_date()
    elif choix == "12":
        print("Au revoir !")
        continuer = False
    else:
        print("Choix invalide. Veuillez réessayer.")
