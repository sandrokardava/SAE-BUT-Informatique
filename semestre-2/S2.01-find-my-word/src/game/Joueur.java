package game;

import java.util.Scanner;

/**
 * Represente le joueur : son pseudo, son score, et la saisie de ses tentatives.
 */
public class Joueur {

    /** Permet de lire les saisies du joueur au clavier. */
    private final Scanner saisie;

    /** Le pseudo du joueur. */
    private String pseudo;

    /** Le score du joueur. */
    private int score;

    /**
     * Construit un joueur avec un score initial de zero.
     */
    public Joueur() {
        this.saisie = new Scanner(System.in);
        this.score = 0;
    }

    /**
     * Demande et enregistre le pseudo du joueur.
     */
    public void pseudoSaisie() {
        System.out.print("Entrez votre nom : ");
        this.pseudo = saisie.nextLine();
    }

    /**
     * Demande au joueur de saisir un mot.
     *
     * @return le mot saisi
     */
    public String motSaisie() {
        return saisie.nextLine();
    }

    /**
     * Retourne le pseudo du joueur.
     *
     * @return le pseudo
     */
    public String getPseudo() {
        return pseudo;
    }

    /**
     * Retourne le score du joueur.
     *
     * @return le score
     */
    public int getScore() {
        return score;
    }

    /**
     * Ajoute des points au score du joueur.
     *
     * @param points le nombre de points a ajouter
     */
    public void ajouterPoints(int points) {
        this.score += points;
    }
}
