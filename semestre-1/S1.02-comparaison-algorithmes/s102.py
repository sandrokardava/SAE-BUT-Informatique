import math
import json

# QUESTION 1 : 
def create_answers_from_text_file(nom_fichier):
    """
    Lit le fichier texte et retourne un dictionnaire.
    """
    dico_reponses = {}
    
    # On ouvre le fichier
    f = open(nom_fichier, "r")
    lignes = f.readlines()
    f.close()
    
    # On parcourt chaque ligne
    for ligne in lignes:
        ligne = ligne.strip()
        if len(ligne) > 0:
            parties = ligne.split(":")
            nom = parties[0]
            
            # Traitement des scores
            str_scores = parties[1].split("/")
            scores = []
            for s in str_scores:
                scores.append(int(s))
            
            # Ajout au dictionnaire
            dico_reponses[nom] = scores
            
    return dico_reponses

# QUESTION 2 :

def Euclidean_distance(answer1, answer2):
    """
    Calcule la distance Euclidienne entre deux listes de scores.
    """
    somme_carres = 0
    i = 0
    while i < len(answer1):
        difference = answer1[i] - answer2[i]
        somme_carres = somme_carres + (difference * difference)
        i += 1
        
    return math.sqrt(somme_carres)

# QUESTION 3 :

def Euclidean_house(answer, references):
    """
    Trouve la maison de la référence la plus proche (distance min).
    """
    # Initialiser avec la première référence
    maison_plus_proche = references[0]["house"]
    distance_minimale = Euclidean_distance(answer, references[0]["answer"])
    
    # Parcourir toutes les autres références
    i = 1
    while i < len(references):
        distance_actuelle = Euclidean_distance(answer, references[i]["answer"])
        
        # Si on trouve une distance plus petite
        if distance_actuelle < distance_minimale:
            distance_minimale = distance_actuelle
            maison_plus_proche = references[i]["house"]
        
        i += 1
    
    return maison_plus_proche

# QUESTION 4 :

def Euclidean_repartition(dictionnaire_reponses, ensemble_references):
    """
    Crée le dictionnaire {Nom: Maison} pour tous les élèves 
    en utilisant la méthode du plus proche voisin.
    """
    repartition = {}
    
    for nom in dictionnaire_reponses:
        reponse_eleve = dictionnaire_reponses[nom]
        maison_eleve = Euclidean_house(reponse_eleve, ensemble_references)
        repartition[nom] = maison_eleve
    
    return repartition

# Calcul du pourcentage d'erreur de cette méthode par rapport à la prédiction du choixpeau pour les élèves de première année.
def nb_erreurs(d1, d2):
    nb_erreurs = 0
    
    eleves = list(d1)
    i = 0
    while i < len(d1):
        if d1[eleves[i]] != d2[eleves[i]]:
            nb_erreurs += 1
        i += 1
    
    return nb_erreurs

# Charger les données
reponses_eleves = create_answers_from_text_file("questionnaire_premiere_annee_10q.txt")

# Charger les références des fondateurs
f = open("houses_ref.json")
references_fondateurs = json.load(f)
f.close()

# Charger l'affectation du choixpeau
f = open("affectation_premiere_annee.json")
affectation_choixpeau = json.load(f)
f.close()

# Calculer la répartition avec la méthode euclidienne
repartition_euclidienne = Euclidean_repartition(reponses_eleves, references_fondateurs)

# Calculer le nombre d'erreurs
erreurs = nb_erreurs(repartition_euclidienne, affectation_choixpeau)
pourcentage = (erreurs / len(reponses_eleves)) * 100

print(f"Nombre d'erreurs: {erreurs}")
print(f"Nombre total d'élèves: {len(reponses_eleves)}")
print(f"Pourcentage d'erreur: {pourcentage:.2f}%")

"""
Avec la méthode du plus proche voisin (4 références des fondateurs) : 20.16% d'erreur (25 erreurs sur 124 élèves):
Cette méthode est meilleure que celle de la SAE S1.01 qui utilisait simplement le score maximum sur 4 questions
"""

# QUESTION 5 :
"""
Avec 40 références (10 par maison) : 16.13% d'erreur (20 erreurs sur 124 élèves).
Donc oui la précision change. En utilisant 40 références, la précision augmente de manière significative, avoir plus de points
de comparaison permet de mieux couvrir les différentes personnalités possibles au sein d'une même maison,
au lieu de se baser uniquement sur le modèle extrême du fondateur.
"""

# QUESTION 6 :
def insertion_position_NN(answer, ref, neighbors):
    """
    Trouve la position d'insertion d'une référence dans un tableau trié.
    """
    # Calculer la distance de la référence à insérer
    distance_ref = Euclidean_distance(answer, ref["answer"])
    
    # Trouver la position d'insertion
    position = 0
    while position < len(neighbors):
        distance_actuelle = Euclidean_distance(answer, neighbors[position]["answer"])
        
        # Si la distance de ref est plus grande, on continue
        if distance_ref >= distance_actuelle:
            position = position + 1
        else:
            # On a trouvé la position
            break
    
    return position

# QUESTION 7 :

def insertion_NN(answer, ref, neighbors, k):
    """
    Insère une référence dans le tableau des k plus proches voisins.
    """
    # Trouver la position d'insertion
    position = insertion_position_NN(answer, ref, neighbors)
    
    # Si la position est inférieure à k, on insère
    if position < k:
        neighbors.insert(position, ref)
        
        # Si le tableau dépasse k éléments, on supprime le dernier
        if len(neighbors) > k:
            neighbors.pop()
            
# QUESTION 8 :

def NN(answer, ensemble_references, k):
    """
    Retourne les k plus proches voisins d'une réponse.
    """
    neighbors = []
    
    # Parcourir toutes les références
    i = 0
    while i < len(ensemble_references):
        insertion_NN(answer, ensemble_references[i], neighbors, k)
        i += 1
    
    return neighbors

# QUESTION 9 :

def NN_house(neighbors):
    """
    Détermine la maison majoritaire parmi les voisins.
    En cas d'égalité, choisit la maison du voisin le plus proche (le premier).
    """
    compteur = {
        "Gryffondor": 0,
        "Serdaigle": 0,
        "Poufsouffle": 0,
        "Serpentard": 0
    }
    
    # On compte les maisons
    for voisin in neighbors:
        maison = voisin["house"]
        compteur[maison] += 1
        
    # On cherche le max
    max_votes = 0
    for m in compteur:
        if compteur[m] > max_votes:
            max_votes = compteur[m]
            
    # On récupère les maisons qui ont ce max
    maisons_gagnantes = []
    for m in compteur:
        if compteur[m] == max_votes:
            maisons_gagnantes.append(m)
            
    # S'il n'y a qu'un gagnant, on le retourne
    if len(maisons_gagnantes) == 1:
        return maisons_gagnantes[0]
    else:
        # En cas d'égalité, on regarde le tout premier voisin (le plus proche)
        plus_proche = neighbors[0]["house"]
        # On vérifie si le plus proche fait partie des gagnants (logiquement oui)
        if plus_proche in maisons_gagnantes:
            return plus_proche
        else:
            # Si le premier n'est pas dans les majoritaires, 
            # on retourne le premier de la liste des gagnants par défaut
            return maisons_gagnantes[0]
    
# QUESTION 10 :
def NN_repartition(dictionnaire_reponses, ensemble_references, k):
    """
    Effectue la répartition de tous les élèves en utilisant les k plus proches voisins.
    """
    repartition = {}
    
    for nom in dictionnaire_reponses:
        reponse_eleve = dictionnaire_reponses[nom]
        voisins = NN(reponse_eleve, ensemble_references, k)
        maison_eleve = NN_house(voisins)
        repartition[nom] = maison_eleve
    
    return repartition

"""
Résultats avec la méthode des k plus proches voisins (40 références) :

k = 1 : 16.13% d'erreur

k = 2 : 16.13% d'erreur

k = 3 : 2.42% d'erreur (meilleur résultat)

k = 4 : 9.68% d'erreur

k = 5 : 12.10% d'erreur

Conclusion : La méthode des 3 plus proches voisins (k=3) est largement meilleure que toutes les méthodes précédentes avec seulement 3 erreurs sur 124 élèves.
Cette valeur de k offre le meilleur équilibre entre précision et généralisation.

"""