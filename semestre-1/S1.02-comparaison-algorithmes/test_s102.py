"""
Tests unitaires pour la SAÉ S1.02
"""

from s102 import *
import json


def test_create_answers_from_text_file():
    """Test de la fonction create_answers_from_text_file"""
    
    # 1) On crée un fichier de test
    nom_fichier = "test_q1.txt"
    f = open(nom_fichier, "w")
    f.write("Lisa Fischer:7/4/8/5/7/10/3/7/8/5\n")
    f.write("Donna Weiss:4/6/2/10/2/10/4/8/7/9\n")
    f.write("Justin Sanchez:6/5/9/2/2/7/6/7/8/4\n")
    f.close()

    # 2) On appelle la fonction
    resultat = create_answers_from_text_file(nom_fichier)

    # 3) Dictionnaire attendu
    attendu = {
        "Lisa Fischer":   [7, 4, 8, 5, 7, 10, 3, 7, 8, 5],
        "Donna Weiss":    [4, 6, 2, 10, 2, 10, 4, 8, 7, 9],
        "Justin Sanchez": [6, 5, 9, 2, 2, 7, 6, 7, 8, 4]
    }

    # 4) Vérification
    assert resultat == attendu
    
    print("Test create_answers_from_text_file: OK")


def test_Euclidean_distance():
    """Test de la fonction Euclidean_distance"""
    # Test avec l'exemple du sujet
    rep1 = [7, 4, 8, 5, 7, 10, 3, 7, 8, 5]
    rep2 = [4, 6, 2, 10, 2, 10, 4, 8, 7, 9]
    distance = Euclidean_distance(rep1, rep2)
    
    # Vérifier que la distance est proche de 10.862780491200215
    assert distance == 10.862780491200215
    
    # Test avec deux réponses identiques
    distance_nulle = Euclidean_distance(rep1, rep1)
    assert distance_nulle == 0
    
    print("Test Euclidean_distance: OK")


def test_Euclidean_house():
    """Test de la fonction Euclidean_house"""
    references = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Poufsouffle", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]}
    ]
    
    # Test avec l'exemple du sujet
    reponse_test = [9, 4, 5, 3, 9, 2, 5, 1, 8, 2]
    maison = Euclidean_house(reponse_test, references)
    assert maison == "Gryffondor"
    
    # Test avec une réponse identique à une référence
    maison2 = Euclidean_house([2, 10, 4, 5, 2, 10, 4, 3, 7, 3], references)
    assert maison2 == "Serdaigle"
    
    print("Test Euclidean_house: OK")


def test_Euclidean_repartition():
    """Test de la fonction Euclidean_repartition"""
    dict_test = {
        "Lisa Fischer": [7, 4, 8, 5, 7, 10, 3, 7, 8, 5],
        "Donna Weiss": [4, 6, 2, 10, 2, 10, 4, 8, 7, 9],
        "Justin Sanchez": [6, 5, 9, 2, 2, 7, 6, 7, 8, 4]
    }
    
    references = [
    {"house": "Gryffondor",  "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]},
    {"house": "Serdaigle",   "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
    {"house": "Poufsouffle", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
    {"house": "Serpentard",  "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
    ]
    
    resultat = Euclidean_repartition(dict_test, references)
    
    assert resultat["Lisa Fischer"] == "Serpentard"
    assert resultat["Donna Weiss"] == "Serpentard"
    assert resultat["Justin Sanchez"] == "Serdaigle"
    
    print("Test Euclidean_repartition: OK")


def test_insertion_position_NN():
    """Test de la fonction insertion_position_NN"""
    references_test = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Poufsouffle", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]}
    ]
    
    answer_test = [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
    ref_proche = {"house": "Serdaigle", "answer": [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]}
    ref_loin = {"house": "Serdaigle", "answer": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]}
    
    pos1 = insertion_position_NN(answer_test, ref_proche, references_test)
    pos2 = insertion_position_NN(answer_test, ref_loin, references_test)
    
    assert pos1 == 0
    assert pos2 == 4
    
    print("Test insertion_position_NN: OK")


def test_NN():
    """Test de la fonction NN"""
    references_test = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Poufsouffle", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]}
    ]
    
    answer_test = [2, 1, 5, 6, 8, 2, 4, 3, 5, 9]
    voisins = NN(answer_test, references_test, 2)
    
    # Vérifier qu'on a bien 2 voisins
    assert len(voisins) == 2
    
    # Vérifier que les voisins sont dans le bon ordre
    assert voisins[0]["house"] == "Poufsouffle"
    assert voisins[1]["house"] == "Gryffondor"
    
    # Vérifier que le tableau est trié
    dist1 = Euclidean_distance(answer_test, voisins[0]["answer"])
    dist2 = Euclidean_distance(answer_test, voisins[1]["answer"])
    assert dist1 <= dist2
    
    print("Test NN: OK")


def test_NN_house():
    """Test de la fonction NN_house"""
    # Test 1: Une maison majoritaire
    neighbors1 = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Gryffondor", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]}
    ]
    
    maison1 = NN_house(neighbors1)
    assert maison1 == "Gryffondor"
    
    # Test 2: Égalité - choisir le plus proche voisin
    neighbors2 = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Gryffondor", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]},
        {"house": "Serpentard", "answer": [8, 6, 6, 10, 8, 5, 5, 6, 7, 8]}
    ]
    
    maison2 = NN_house(neighbors2)
    assert maison2 == "Serpentard"
    
    print("Test NN_house: OK")


def test_NN_repartition():
    """Test de la fonction NN_repartition"""
    dict_test = {
        "Lisa Fischer": [7, 4, 8, 5, 7, 10, 3, 7, 8, 5],
        "Donna Weiss": [4, 6, 2, 10, 2, 10, 4, 8, 7, 9]
    }
    
    references = [
        {"house": "Serpentard", "answer": [4, 6, 5, 9, 1, 7, 3, 10, 9, 8]},
        {"house": "Poufsouffle", "answer": [3, 4, 9, 3, 6, 5, 10, 1, 9, 9]},
        {"house": "Serdaigle", "answer": [2, 10, 4, 5, 2, 10, 4, 3, 7, 3]},
        {"house": "Gryffondor", "answer": [9, 3, 6, 2, 10, 2, 5, 1, 8, 2]}
    ]
    
    resultat = NN_repartition(dict_test, references, 3)
    
    # Vérifier que les maisons sont valides
    maisons_valides = ["Gryffondor", "Serdaigle", "Poufsouffle", "Serpentard"]
    for nom in resultat:
        assert resultat[nom] in maisons_valides
    
    print("Test NN_repartition: OK")


if __name__ == "__main__":
    print("-- EXECUTION DES TESTS UNITAIRES --\n")
    test_create_answers_from_text_file()
    test_Euclidean_distance()
    test_Euclidean_house()
    test_Euclidean_repartition()
    test_insertion_position_NN()
    test_NN()
    test_NN_house()
    test_NN_repartition()
    print("\n-- TOUS LES TESTS SONT PASSÉS --")
