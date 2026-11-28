"""Étape 2 : comparer les 4 règles (2 du cours + 2 nouvelles) sur les mêmes graines.

    python experience_etape2.py                  # graines 0 à 999
    python experience_etape2.py --nb-graines 200

Pour une même graine, les 4 règles partent des mêmes couleurs de départ.

Produit :
    graphique_3_depart_et_vainqueur_etape2.png   la couleur dominante au départ gagne-t-elle ? (4 règles)
    graphique_4_duree_etape2.png                 combien de tours faut-il, pour chaque graine ? (4 règles)
"""
import argparse
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import jeu_tee_shirt as jeu
import experience_graines as base

REGLES_ETAPE_2 = ("majorite", "recompense", "copie_dernier", "majorite_ponderee")


def graphique_duree_grille(resultats, fichier):
    """Un graphique par règle, tous avec la même échelle verticale pour pouvoir les comparer.
    Un point = une graine. Une croix noire en haut = partie sans consensus avant TOURS_MAX."""
    nb_lignes = (len(resultats) + 1) // 2
    fig, axes = plt.subplots(nb_lignes, 2, figsize=(13, 4.6 * nb_lignes), sharex=True, sharey=True,
                             squeeze=False)
    axes = axes.flatten()
    for ax in axes[len(resultats):]:
        ax.axis("off")

    for ax, (nom, parties) in zip(axes, resultats.items()):
        base.style_axes(ax)
        ax.grid(axis="y", color=base.GRILLE, linewidth=0.8)
        ax.grid(axis="x", visible=False)

        convergees = [(p[0], p[1]) for p in parties if p[1] is not None]
        echecs = [p[0] for p in parties if p[1] is None]
        ax.scatter([g for g, _ in convergees], [t for _, t in convergees], s=26,
                   color=base.COULEUR_REGLE[nom], alpha=0.75, edgecolor="white", linewidth=0.5)
        if convergees:
            mediane = statistics.median(t for _, t in convergees)
            ax.axhline(mediane, color=base.COULEUR_REGLE[nom], linewidth=1.8, zorder=1)
            ax.text(parties[-1][0], mediane, f" médiane : {mediane:.0f}", va="bottom", ha="right",
                    fontsize=11, color=base.ENCRE, fontweight="bold")

        ax.set_title(base.NOM_REGLE[nom], loc="left", fontsize=12.5, color=base.ENCRE, fontweight="bold")
        ax.set_xlabel("graine (une graine = une partie)", color=base.ENCRE_DOUCE, fontsize=11)
        ax.set_ylabel("tours avant consensus", color=base.ENCRE_DOUCE, fontsize=11)

    # Même échelle pour tous, d'après la plus longue partie qui a convergé (toutes règles).
    # Les croix (pas de consensus) sont posées en haut de l'axe, sans écraser les autres points.
    plus_grand = max(p[1] for parties in resultats.values() for p in parties if p[1] is not None)
    for ax, (nom, parties) in zip(axes, resultats.items()):
        ax.set_ylim(0, plus_grand * 1.15)
        echecs = [p[0] for p in parties if p[1] is None]
        if echecs:
            ax.scatter(echecs, [plus_grand * 1.07] * len(echecs), marker="x", s=40, color="black")
            ax.text(0.99, 0.80 if len(echecs) < len(parties) else 0.55,
                    f"croix = pas de consensus en {jeu.TOURS_MAX} tours ({len(echecs)}/{len(parties)} parties)",
                    transform=ax.transAxes, ha="right", fontsize=10.5, color=base.ENCRE_DOUCE)

    fig.tight_layout()
    fig.savefig(fichier, dpi=150, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Étape 2 : comparer 4 règles")
    parser.add_argument("--nb-graines", type=int, default=1000, help="graines 0 à nb-1")
    args = parser.parse_args()

    resultats = base.jouer_toutes_les_graines(range(args.nb_graines), REGLES_ETAPE_2)
    base.resume_texte(resultats)
    base.graphique_depart_et_vainqueur(resultats, "graphique_3_depart_et_vainqueur_etape2.png")
    graphique_duree_grille(resultats, "graphique_4_duree_etape2.png")
    print("\nImages écrites : graphique_3_depart_et_vainqueur_etape2.png, graphique_4_duree_etape2.png")


if __name__ == "__main__":
    main()