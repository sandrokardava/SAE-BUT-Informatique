package game;

/**
 * Resultat de l'analyse d'une lettre d'une tentative par rapport au mot secret.
 * OK      : la lettre est a la bonne position.
 * PRESENT : la lettre existe dans le mot mais a une autre position.
 * ABSENT  : la lettre n'existe pas dans le mot secret.
 */
public enum ResultatLettre {
    OK,
    PRESENT,
    ABSENT
}
