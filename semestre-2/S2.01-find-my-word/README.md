# S2.01 – Développement d'une application : Find My Word

**Semestre 2 · Binôme avec Soulayman Kaddour · Java (programmation orientée objet)**

## Le sujet

Développer en Java un jeu de type *Wordle* jouable dans le terminal. Le joueur a 6 essais pour deviner un mot secret de 5 lettres. Après chaque essai, chaque lettre est marquée :

- **OK** : bonne lettre, bien placée ;
- **PRESENT** : la lettre est dans le mot, mais ailleurs ;
- **ABSENT** : la lettre n'est pas dans le mot.

## Ce que nous avons réalisé

La conception et le code ont été faits à deux, en avançant ensemble sur chaque partie (programmation en binôme).


- Une **conception orientée objet** en 10 classes, documentée par un diagramme UML.
- Une **interface `WordRepository`** avec deux implémentations :
  - `WordRepositoryAleatoire` tire un mot au hasard dans un fichier JSON de mots ;
  - `WordRepositoryFixe` impose un mot connu, pratique pour tester.
- Une **énumération `ResultatLettre`** (OK, PRESENT, ABSENT) pour le résultat de chaque lettre.
- Validation des saisies : longueur du mot et caractères autorisés.
- Séparation claire entre la logique du jeu (`Game`), le joueur (`Joueur`) et l'affichage (`Affichage`).
- Code entièrement commenté en Javadoc.

![Diagramme UML](uml/uml.png)

## Lancer le jeu

Depuis ce dossier, avec un JDK installé :

```bash
javac -encoding UTF-8 -cp lib/wordset.jar -d bin src/game/*.java
java -cp bin:lib/wordset.jar game.Main
```

Sous Windows, remplacer `bin:lib/wordset.jar` par `bin;lib/wordset.jar`.

## Fichiers

| Dossier | Contenu |
| --- | --- |
| `src/game/` | Code source du jeu |
| `data/mots.json` | Dictionnaire des mots de 5 lettres |
| `lib/wordset.jar` | Bibliothèque de lecture du dictionnaire, fournie avec le sujet |
| `tests/` | Programme de test de la bibliothèque |
| `uml/` | Diagramme de classes |
