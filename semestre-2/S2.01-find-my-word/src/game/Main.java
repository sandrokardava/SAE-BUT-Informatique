package game;

/**
 * Point d'entree du programme Find My Word.
 */
public class Main {

    /**
     * Lance une partie de Find My Word.
     *
     * @param args arguments de la ligne de commande (non utilises)
     * @throws Exception si le chargement du fichier de mots echoue
     */
    public static void main(String[] args) throws Exception {
        Joueur joueur = new Joueur();
        WordRepository repo = new WordRepositoryAleatoire("data/mots.json");
        Affichage affichage = new Affichage();

        Game partie = new Game(joueur, repo, affichage);
        partie.lancerPartie();
    }
}
