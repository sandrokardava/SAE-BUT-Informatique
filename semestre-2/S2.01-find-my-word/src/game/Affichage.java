package game;

import java.util.List;

/**
 * Responsable de l'affichage du jeu (grille, messages, resultats).
 * Cette classe separe la presentation de la logique metier geree par Game.
 */
public class Affichage {

    /**
     * Affiche le titre du jeu
     */
    public void afficherTitre() {
        System.out.println("=====================================");
        System.out.println("FIND MY WORD - BUT1");
        System.out.println("=====================================");
    }

    /**
     * Affiche un message de bienvenue
     *
     * @param pseudo le nom du joueur
     */
    public void afficherBienvenue(String pseudo) {
        System.out.println("Bonjour " + pseudo);
    }

    /**
     * Affiche la grille des tentatives deja jouees
     *
     * @param tentatives la liste des tentatives effectuees
     */
    public void afficherGrille(List<Tentative> tentatives) {
        if (tentatives.isEmpty()) {
            System.out.println("[ ][ ][ ][ ][ ] -> ****** ****** ****** ****** ******");
        }
        for (Tentative tentative : tentatives) {
            afficherTentative(tentative);
        }
    }

    /**
     * Affiche une tentative : le mot et le resultat de chaque lettre
     *
     * @param tentative la tentative a afficher
     */
    public void afficherTentative(Tentative tentative) {
        String mot = tentative.getMot().getMot().toUpperCase();
        StringBuilder ligne = new StringBuilder();
        for (int i = 0; i < mot.length(); i++) {
            ligne.append("[ ").append(mot.charAt(i)).append(" ]");
        }
        ligne.append(" -> ");
        for (int i = 0; i < tentative.getResultats().length; i++) {
            ligne.append(tentative.getResultat(i)).append(" ");
        }
        System.out.println(ligne.toString().trim());
    }

    /**
     * Affiche un separateur entre deux tours
     */
    public void afficherSeparateur() {
        System.out.println("-------------");
    }

    /**
     * Demande au joueur de saisir une tentative
     *
     * @param numero le numero de la tentative
     */
    public void demanderTentative(int numero) {
        System.out.print("Tentative " + numero + " : ");
    }

    /**
     * Affiche un message d'erreur
     *
     * @param message le message a afficher
     */
    public void afficherErreur(String message) {
        System.out.println("Erreur : " + message);
    }

    /**
     * Affiche le message de victoire
     *
     * @param pseudo  le nom du joueur
     * @param essais  le nombre d'essais utilises
     * @param points  les points gagnes
     */
    public void afficherVictoire(String pseudo, int essais, int points) {
        System.out.println("Bravo " + pseudo + " !");
        System.out.println("Vous avez trouve le mot en " + essais + " essais.");
        System.out.println("Vous avez acquis : " + points + " points");
    }

    /**
     * Affiche le message de defaite
     *
     * @param motSecret le mot secret a reveler
     */
    public void afficherDefaite(String motSecret) {
        System.out.println("Vous avez utilise tous vos essais.");
        System.out.println("Partie perdue.");
        System.out.println("Le mot secret etait : " + motSecret);
    }
}
