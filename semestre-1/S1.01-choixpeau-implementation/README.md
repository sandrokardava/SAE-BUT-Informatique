# S1.01 – Implémentation d'un besoin client : le « choixpeau » de Poudlard

**Semestre 1 · Binôme avec Mehdy Amrouche · Python / Jupyter**

## Le sujet

Le choixpeau magique de Poudlard est détruit. Il faut répartir les élèves de première année dans les quatre maisons (Gryffondor, Serdaigle, Poufsouffle, Serpentard) à partir de leurs réponses à un questionnaire de 4 questions notées de 1 à 10.

## Ce que nous avons réalisé

- Lecture d'un fichier de réponses (`nom:R1/R2/R3/R4`) et construction d'une structure de données.
- Fonctions de répartition des élèves selon leurs scores (`maison`, `repartition`).
- Comparaison avec l'affectation officielle du choixpeau (`nb_erreurs`) : environ **57 % d'erreur**.
- Comparaison avec une répartition aléatoire répétée 100 fois : environ **75 % d'erreur**.
- Une fonction de tests unitaires pour chaque fonction (fichiers normaux, un seul élève, fichier vide…).

La suite du projet, avec un algorithme plus performant (k plus proches voisins), est dans la [SAÉ S1.02](../S1.02-comparaison-algorithmes).

## Lancer le projet

```bash
pip install jupyter
jupyter notebook choixpeau.ipynb
```

Les questions 6 et 7 lisent deux fichiers placés dans ce dossier : `affectation_premiere_annee.json` (fourni) et `questionnaire_premiere_annee.txt` (le fichier de réponses à 4 questions fourni avec le sujet).

## Compétences mobilisées

- Respect d'un cahier des charges
- Code documenté (docstrings) et testé
- Manipulation de fichiers, de listes et de dictionnaires en Python
