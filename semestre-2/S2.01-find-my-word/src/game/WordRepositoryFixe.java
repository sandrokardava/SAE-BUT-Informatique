package game;

/**
 * Source de mots qui retourne toujours le meme mot secret.
 * Utile pour les tests (resultat previsible).
 */
public class WordRepositoryFixe implements WordRepository {

    /** Le mot secret fixe. */
    private final Word motFixe;

    /**
     * Construit le repository avec un mot secret impose.
     *
     * @param motFixe le mot secret a utiliser
     */
    public WordRepositoryFixe(Word motFixe) {
        this.motFixe = motFixe;
    }

    /**
     * Retourne toujours le meme mot secret.
     *
     * @return le mot secret fixe
     */
    @Override
    public Word getMotSecret() {
        return motFixe;
    }
}
