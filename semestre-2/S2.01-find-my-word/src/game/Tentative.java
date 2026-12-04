package game;

/**
 * Represente une tentative du joueur : le mot propose et le resultat
 * de l'analyse de chacune de ses lettres.
 */
public class Tentative {

    /** Le mot propose par le joueur. */
    private final Word mot;

    /** Le resultat de l'analyse pour chaque lettre du mot. */
    private final ResultatLettre[] resultats;

    /**
     * Construit une tentative a partir du mot propose.
     *
     * @param mot le mot propose par le joueur
     */
    public Tentative(Word mot) {
        this.mot = mot;
        this.resultats = new ResultatLettre[Word.NB_LETTRES_MAX];
    }

    /**
     * Retourne le mot propose.
     *
     * @return le mot de la tentative
     */
    public Word getMot() {
        return mot;
    }

    /**
     * Retourne le tableau des resultats de l'analyse.
     *
     * @return les resultats lettre par lettre
     */
    public ResultatLettre[] getResultats() {
        return resultats;
    }

    /**
     * Retourne le resultat de l'analyse pour une position donnee.
     *
     * @param i la position de la lettre
     * @return le resultat a la position i
     */
    public ResultatLettre getResultat(int i) {
        return resultats[i];
    }

    /**
     * Definit le resultat de l'analyse pour une position donnee.
     *
     * @param i      la position de la lettre
     * @param result le resultat a enregistrer
     */
    public void setResultat(int i, ResultatLettre result) {
        resultats[i] = result;
    }
}
