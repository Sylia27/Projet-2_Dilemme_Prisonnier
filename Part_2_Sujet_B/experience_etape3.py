"""Étape 3 : deux modifications du jeu, Têtus et Mémoire.

    python experience_etape3.py                  # graines 0 à 999
    python experience_etape3.py --nb-graines 200

Têtus  : une proportion d'agents (tous rouges) ne change jamais de couleur. On fait varier cette proportion.
Mémoire : on fait varier le nombre de tours dont chaque agent se souvient.

Pour chaque valeur du paramètre et chaque règle, on joue les mêmes graines (0 à nb-1).
On mesure : le taux de parties qui arrivent au consensus, et la médiane du nombre de tours
(calculée sur les parties qui ont convergé).

Produit :
    graphique_5_tetus.png     taux de convergence et nombre de tours selon la proportion de têtus
    graphique_6_memoire.png   taux de convergence et nombre de tours selon la longueur de la mémoire
"""
import argparse
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import jeu_tee_shirt as jeu
import experience_graines as base

REGLES_ETAPE_3 = ("majorite", "recompense", "majorite_ponderee")
POURCENTAGES_TETUS = (0, 5, 10, 20)     # 0 % = le jeu de l'étape 2 (référence)
LONGUEURS_MEMOIRE = (1, 3, 5, 10)       # 5 = la valeur de base


def jouer_series(graines, regle, nb_tetus=0, taille_memoire=jeu.TAILLE_MEMOIRE):
    """Joue une partie par graine. Renvoie (taux de convergence en %, médiane des tours, nb de parties)."""
    tours = []
    for graine in graines:
        t, _, _ = jeu.jouer_une_partie(jeu.REGLES[regle], graine, nb_tetus=nb_tetus,
                                       taille_memoire=taille_memoire)
        if t is not None:
            tours.append(t)
    taux = 100 * len(tours) / len(graines)
    mediane = statistics.median(tours) if tours else None
    return taux, mediane, len(tours)


def experience(graines, nom, valeurs, parametre):
    """parametre = 'tetus' (valeurs en %) ou 'memoire' (valeurs en nombre de tours)."""
    resultats = {regle: [] for regle in REGLES_ETAPE_3}
    print(f"\n##### {nom} #####")
    for regle in REGLES_ETAPE_3:
        print(f"\n=== {base.NOM_REGLE[regle]} ===")
        for valeur in valeurs:
            if parametre == "tetus":
                taux, mediane, nb = jouer_series(graines, regle, nb_tetus=round(jeu.NB_AGENTS * valeur / 100))
                etiquette = f"{valeur:3d} % de têtus"
            else:
                taux, mediane, nb = jouer_series(graines, regle, taille_memoire=valeur)
                etiquette = f"mémoire {valeur:2d}"
            texte_mediane = f"{mediane:.0f}" if mediane is not None else "aucune partie convergée"
            print(f"{etiquette} : {nb}/{len(graines)} parties convergent ({taux:.0f} %), "
                  f"médiane des tours : {texte_mediane}")
            resultats[regle].append((valeur, taux, mediane))
    return resultats


def graphique(resultats, valeurs, etiquette_x, fichier):
    """Deux panneaux : taux de convergence (gauche) et médiane des tours (droite), une ligne par règle."""
    fig, (ax_taux, ax_tours) = plt.subplots(1, 2, figsize=(13, 5.2))
    for ax in (ax_taux, ax_tours):
        base.style_axes(ax)
        ax.grid(axis="y", color=base.GRILLE, linewidth=0.8)
        ax.grid(axis="x", visible=False)
        ax.set_xticks(valeurs)
        ax.set_xlabel(etiquette_x, color=base.ENCRE_DOUCE, fontsize=11.5)

    for regle, points in resultats.items():
        couleur = base.COULEUR_REGLE[regle]
        ax_taux.plot([p[0] for p in points], [p[1] for p in points], marker="o", markersize=7,
                     linewidth=2, color=couleur, label=base.NOM_REGLE[regle])
        avec_mediane = [(p[0], p[2]) for p in points if p[2] is not None]
        ax_tours.plot([v for v, _ in avec_mediane], [m for _, m in avec_mediane], marker="o", markersize=7,
                      linewidth=2, color=couleur, label=base.NOM_REGLE[regle])

    ax_taux.set_ylabel("parties qui arrivent au consensus (%)", color=base.ENCRE_DOUCE, fontsize=11.5)
    ax_taux.set_ylim(-3, 103)
    ax_tours.set_ylabel("médiane des tours (parties convergées)", color=base.ENCRE_DOUCE, fontsize=11.5)
    ax_tours.set_ylim(0, None)
    leg = ax_taux.legend(loc="lower right", frameon=False, fontsize=11)
    for texte in leg.get_texts():
        texte.set_color(base.ENCRE)

    fig.tight_layout()
    fig.savefig(fichier, dpi=150, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Étape 3 : têtus et mémoire")
    parser.add_argument("--nb-graines", type=int, default=1000, help="graines 0 à nb-1")
    args = parser.parse_args()
    graines = range(args.nb_graines)

    res_tetus = experience(graines, "TÊTUS (tous rouges)", POURCENTAGES_TETUS, "tetus")
    graphique(res_tetus, POURCENTAGES_TETUS, "proportion de têtus (%)", "graphique_5_tetus.png")

    res_memoire = experience(graines, "MÉMOIRE", LONGUEURS_MEMOIRE, "memoire")
    graphique(res_memoire, LONGUEURS_MEMOIRE, "longueur de la mémoire (tours)", "graphique_6_memoire.png")

    print("\nImages écrites : graphique_5_tetus.png, graphique_6_memoire.png")


if __name__ == "__main__":
    main()