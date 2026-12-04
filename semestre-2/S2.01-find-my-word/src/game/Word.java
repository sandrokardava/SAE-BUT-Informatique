package game;

/**
 * Represente un mot du jeu.
 * Cette classe encapsule les regles metier permettant de verifier la validite
 * d'un mot (longueur, lettres uniques, caracteres alphabetiques).
 */
public class Word {

    /** Nombre de lettres attendu pour un mot du jeu. */
    public static final int NB_LETTRES_MAX = 5;

    /** Le mot (en minuscules). */
    private final String mot;

    /**
     * Construit un mot a partir d'une chaine de caracteres.
     *
     * @param mot la chaine representant le mot
     */
    public Word(String mot) {
        this.mot = mot.toLowerCase();
    }

    /**
     * Retourne le mot.
     *
     * @return le mot
     */
    public String getMot() {
        return mot;
    }

    /**
     * Indique si le mot a la bonne longueur.
     *
     * @return true si le mot contient exactement NB_LETTRES_MAX lettres
     */
    public boolean longueurMotValide() {
        return mot.length() == NB_LETTRES_MAX;
    }

    /**
     * Indique si toutes les lettres du mot sont differentes.
     *
     * @return true si aucune lettre n'est repetee
     */
    public boolean aDesLettresUniques() {
        for (int i = 0; i < mot.length(); i++) {
            for (int j = i + 1; j < mot.length(); j++) {
                if (mot.charAt(i) == mot.charAt(j)) {
                    return false;
                }
            }
        }
        return true;
    }

    /**
     * Indique si le mot ne contient que des lettres de l'alphabet.
     *
     * @return true si tous les caracteres sont alphabetiques
     */
    public boolean contientQueDesLettres() {
        for (int i = 0; i < mot.length(); i++) {
            if (!Character.isLetter(mot.charAt(i))) {
                return false;
            }
        }
        return true;
    }

    /**
     * Indique si le mot respecte toutes les regles du jeu.
     *
     * @return true si le mot est valide
     */
    public boolean estValide() {
        return longueurMotValide() && contientQueDesLettres() && aDesLettresUniques();
    }
}
