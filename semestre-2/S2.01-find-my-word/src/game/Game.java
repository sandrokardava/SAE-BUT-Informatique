package game;

import java.util.ArrayList;
import java.util.List;

/**
 * Gere le deroulement d'une partie de Find My Word :
 * choix du mot secret, validation et analyse des tentatives,
 * suivi des essais et detection de la fin de partie.
 */
public class Game {

    /** Nombre maximal de tentatives autorisees. */
    public static final int MAX_TENTATIVES = 6;

    /** Le mot secret a deviner. */
    private final Word motSecret;

    /** La source du mot secret. */
    private final WordRepository repo;

    /** Le joueur. */
    private final Joueur joueur;

    /** La gestion de l'affichage. */
    private final Affichage affichage;

    /** L'historique des tentatives valides du joueur. */
    private final List<Tentative> tentatives;

    /**
     * Construit une partie.
     *
     * @param joueur    le joueur
     * @param repo      la source du mot secret
     * @param affichage la gestion de l'affichage
     */
    public Game(Joueur joueur, WordRepository repo, Affichage affichage) {
        this.joueur = joueur;
        this.repo = repo;
        this.affichage = affichage;
        this.motSecret = repo.getMotSecret();
        this.tentatives = new ArrayList<>();
    }

    /**
     * Lance et deroule une partie complete jusqu'a la victoire ou la defaite.
     */
    public void lancerPartie() {
        affichage.afficherTitre();
        joueur.pseudoSaisie();
        affichage.afficherBienvenue(joueur.getPseudo());
        affichage.afficherGrille(tentatives);

        while (!finDePartie()) {
            jouerUnTour();
        }

        afficherResultat();
    }

    /**
     * Joue un tour : saisit une tentative valide, l'analyse et l'enregistre.
     */
    private void jouerUnTour() {
        affichage.demanderTentative(tentatives.size() + 1);
        Word motPropose = saisirTentativeValide();

        Tentative tentative = jouerTentative(motPropose);
        tentatives.add(tentative);

        affichage.afficherGrille(tentatives);
        affichage.afficherSeparateur();
    }

    /**
     * Demande au joueur de saisir un mot jusqu'a obtenir une proposition valide.
     * Une saisie invalide n'est pas comptabilisee comme un essai.
     *
     * @return un mot valide
     */
    private Word saisirTentativeValide() {
        while (true) {
            Word mot = new Word(joueur.motSaisie());
            if (mot.estValide()) {
                return mot;
            }
            afficherErreurValidite(mot);
            affichage.demanderTentative(tentatives.size() + 1);
        }
    }

    /**
     * Affiche le message d'erreur correspondant a la regle non respectee.
     *
     * @param mot le mot invalide
     */
    private void afficherErreurValidite(Word mot) {
        if (!mot.longueurMotValide()) {
            affichage.afficherErreur("le mot doit contenir exactement 5 lettres.");
        } else if (!mot.contientQueDesLettres()) {
            affichage.afficherErreur("le mot doit contenir uniquement des lettres.");
        } else {
            affichage.afficherErreur("le mot ne doit pas contenir de lettre repetee.");
        }
    }

    /**
     * Cree une tentative a partir d'un mot propose et analyse ses lettres.
     *
     * @param motPropose le mot propose par le joueur
     * @return la tentative analysee
     */
    public Tentative jouerTentative(Word motPropose) {
        Tentative tentative = new Tentative(motPropose);
        analyserTentative(tentative);
        return tentative;
    }

    /**
     * Analyse chaque lettre de la tentative par rapport au mot secret
     * et enregistre le resultat (OK / PRESENT / ABSENT).
     *
     * @param tentative la tentative a analyser
     */
    private void analyserTentative(Tentative tentative) {
        String propose = tentative.getMot().getMot();
        String secret = motSecret.getMot();

        for (int i = 0; i < propose.length(); i++) {
            char lettre = propose.charAt(i);
            if (lettre == secret.charAt(i)) {
                tentative.setResultat(i, ResultatLettre.OK);
            } else if (secret.indexOf(lettre) != -1) {
                tentative.setResultat(i, ResultatLettre.PRESENT);
            } else {
                tentative.setResultat(i, ResultatLettre.ABSENT);
            }
        }
    }

    /**
     * Indique si la partie est terminee (victoire ou nombre d'essais atteint).
     *
     * @return true si la partie est finie
     */
    public boolean finDePartie() {
        return estGagnant() || tentatives.size() >= MAX_TENTATIVES;
    }

    /**
     * Indique si la derniere tentative a permis de trouver le mot secret.
     *
     * @return true si le joueur a gagne
     */
    public boolean estGagnant() {
        if (tentatives.isEmpty()) {
            return false;
        }
        Tentative derniere = tentatives.get(tentatives.size() - 1);
        return derniere.getMot().getMot().equals(motSecret.getMot());
    }

    /**
     * Affiche le resultat final et met a jour le score en cas de victoire.
     */
    private void afficherResultat() {
        if (estGagnant()) {
            int essais = tentatives.size();
            int points = calculerPoints(essais);
            joueur.ajouterPoints(points);
            affichage.afficherVictoire(joueur.getPseudo(), essais, points);
        } else {
            affichage.afficherDefaite(motSecret.getMot());
        }
    }

    /**
     * Calcule les points gagnes selon le nombre d'essais.
     * Six points au premier essai, cinq au deuxieme, ... un au sixieme.
     *
     * @param essais le nombre d'essais utilises pour trouver le mot
     * @return les points obtenus
     */
    private int calculerPoints(int essais) {
        return MAX_TENTATIVES - essais + 1;
    }
}
