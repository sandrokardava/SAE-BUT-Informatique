package game;

import words.JsonWordSet;
import words.WordSet;

/**
 * Source de mots qui choisit un mot secret aleatoirement parmi les mots
 * contenus dans un fichier JSON. Utilise la bibliotheque WordSet fournie.
 */
public class WordRepositoryAleatoire implements WordRepository {

    /** La liste de mots chargee depuis le fichier JSON. */
    private final WordSet mots;

    /**
     * Construit le repository a partir d'un fichier JSON de mots.
     *
     * @param fichier le chemin du fichier JSON
     * @throws Exception si la lecture du fichier echoue
     */
    public WordRepositoryAleatoire(String fichier) throws Exception {
        this.mots = new JsonWordSet(fichier);
    }

    /**
     * Retourne un mot secret choisi aleatoirement dans la liste.
     *
     * @return le mot secret
     */
    @Override
    public Word getMotSecret() {
        return new Word(mots.random());
    }
}
