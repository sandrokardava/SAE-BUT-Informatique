# S1.02 – Comparaison d'approches algorithmiques : k plus proches voisins

**Semestre 1 · Binôme avec Mehdy Amrouche · Python / pytest**

## Le sujet

Suite de la [SAÉ S1.01](../S1.01-choixpeau-implementation) : améliorer la répartition des 124 élèves de Poudlard, cette fois avec un questionnaire de 10 questions, en comparant plusieurs algorithmes à l'affectation officielle du choixpeau.

## Ce que nous avons réalisé

- Calcul de la **distance euclidienne** entre les réponses d'un élève et des profils de référence.
- Répartition par **plus proche voisin**, puis par **k plus proches voisins (k-NN)** avec vote majoritaire et gestion des égalités.
- Tests unitaires avec **pytest** (8 tests).

## Résultats

| Méthode | Taux d'erreur |
| --- | --- |
| Plus proche voisin, 4 références (les fondateurs) | 20,16 % |
| Plus proche voisin, 40 références | 16,13 % |
| **k-NN avec k = 3, 40 références** | **2,42 %** (3 erreurs sur 124) |
| k-NN avec k = 4 | 9,68 % |
| k-NN avec k = 5 | 12,10 % |

Pour comparaison, la méthode de la S1.01 donnait environ 57 % d'erreur.

## Lancer le projet

```bash
pip install pytest
python3 s102.py          # calcule la répartition et le taux d'erreur
python3 -m pytest -q     # lance les tests unitaires
```

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `s102.py` | Algorithmes (distance euclidienne, plus proche voisin, k-NN) |
| `test_s102.py` | Tests unitaires pytest |
| `questionnaire_premiere_annee_10q.txt` | Réponses des 124 élèves |
| `houses_ref.json`, `houses_multiple_refs.json` | Profils de référence (4 et 40) |
| `affectation_premiere_annee.json` | Affectation officielle du choixpeau |
