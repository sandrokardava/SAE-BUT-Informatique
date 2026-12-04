package game;

/**
 * Source de mots pour le jeu. Permet d'obtenir le mot secret d'une partie.
 * Deux implementations sont prevues :
 *  - une recuperation aleatoire (jeu reel),
 *  - une recuperation d'un mot fixe (tests).
 */
public interface WordRepository {

    /**
     * Retourne le mot secret de la partie.
     *
     * @return le mot secret
     */
    Word getMotSecret();
}
