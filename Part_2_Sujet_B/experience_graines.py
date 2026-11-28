"""Faire varier la graine : même jeu, 200 parties, deux graphiques.

    python experience_graines.py                 # graines 0 à 199
    python experience_graines.py --nb-graines 200

Chaque graine = une partie différente (couleurs de départ et paires différentes).
Pour une même graine, les deux règles partent exactement des mêmes couleurs de départ.

Produit :
    graphique_1_depart_et_vainqueur.png   la couleur dominante au départ gagne-t-elle ?
    graphique_2_duree.png                 combien de tours faut-il, pour chaque graine ?
"""
import argparse
import random
import statistics

import matplotlib
matplotlib.use("Agg")  # écrit des fichiers, pas besoin d'écran
import matplotlib.pyplot as plt

import jeu_tee_shirt as jeu

NOM_REGLE = {"majorite": "Majorité simple", "recompense": "Récompense cumulée",
             "copie_dernier": "Copie du dernier partenaire",
             "majorite_ponderee": "Majorité pondérée par la récence"}
REGLES_ETAPE_1 = ("majorite", "recompense")
COULEUR_TEESHIRT = {jeu.ROUGE: "#d93a3a", jeu.BLEU: "#2a6fdb"}   # points du graphique 1
COULEUR_REGLE = {"majorite": "#6a4ce2", "recompense": "#f47230",
                 "copie_dernier": "#1b9e8a", "majorite_ponderee": "#d6409f"}  # points du graphique 2
ENCRE, ENCRE_DOUCE, GRILLE = "#191919", "#666666", "#e6e6e6"


# ----------------------------------------------------------------------------
# 1. Jouer les parties : une par graine et par règle
# ----------------------------------------------------------------------------
def jouer_toutes_les_graines(graines, noms_regles=REGLES_ETAPE_1):
    """Renvoie {règle: [(graine, tours, gagnante, rouges_au_depart), ...]}.
    tours et gagnante valent None si la partie n'a pas convergé avant TOURS_MAX."""
    resultats = {}
    for nom in noms_regles:
        regle = jeu.REGLES[nom]
        resultats[nom] = []
        for graine in graines:
            tours, gagnante, rouges = jeu.jouer_une_partie(regle, graine)
            resultats[nom].append((graine, tours, gagnante, rouges))
    return resultats


def couleur_dominante_au_depart(rouges):
    """Rouge si plus de 50 rouges au départ, bleu si moins de 50, None si égalité."""
    if rouges > jeu.NB_AGENTS / 2:
        return jeu.ROUGE
    if rouges < jeu.NB_AGENTS / 2:
        return jeu.BLEU
    return None


# ----------------------------------------------------------------------------
# 2. Un résumé en texte (les chiffres à recopier dans le journal)
# ----------------------------------------------------------------------------
def resume_texte(resultats):
    for nom, parties in resultats.items():
        convergees = [p for p in parties if p[1] is not None]
        avec_dominante = [p for p in convergees if couleur_dominante_au_depart(p[3]) is not None]
        gagne = [p for p in avec_dominante if p[2] == couleur_dominante_au_depart(p[3])]
        tours = [p[1] for p in convergees]
        rouge = sum(1 for p in convergees if p[2] == jeu.ROUGE)
        print(f"\n=== {NOM_REGLE[nom]} ({len(parties)} parties) ===")
        print(f"Parties qui ont convergé : {len(convergees)}/{len(parties)}")
        if not convergees:
            continue
        print(f"Départ à égalité parfaite (pas de couleur dominante) : "
              f"{len(convergees) - len(avec_dominante)} parties")
        print(f"La couleur dominante au départ gagne : {len(gagne)}/{len(avec_dominante)} "
              f"({100 * len(gagne) / len(avec_dominante):.0f} %)")
        print(f"Couleur gagnante : rouge {rouge}, bleu {len(convergees) - rouge}")
        print(f"Tours pour converger : médiane {statistics.median(tours):.0f}, "
              f"min {min(tours)}, max {max(tours)}")


# ----------------------------------------------------------------------------
# 3. Graphique 1 : couleur dominante au départ -> couleur qui gagne
#    Un point = une partie (une graine).
# ----------------------------------------------------------------------------
def style_axes(ax):
    for cote in ("top", "right"):
        ax.spines[cote].set_visible(False)
    for cote in ("left", "bottom"):
        ax.spines[cote].set_color("#b3b3b3")
    ax.tick_params(colors=ENCRE_DOUCE, labelsize=11)
    ax.grid(axis="x", color=GRILLE, linewidth=0.8)
    ax.set_axisbelow(True)


def graphique_depart_et_vainqueur(resultats, fichier):
    nb_lignes = (len(resultats) + 1) // 2   # 2 graphiques par ligne
    fig, axes = plt.subplots(nb_lignes, 2, figsize=(13, 5.2 * nb_lignes), sharey=True, sharex=True,
                             squeeze=False)
    axes = axes.flatten()
    for ax in axes[len(resultats):]:
        ax.axis("off")  # case vide si le nombre de règles est impair
    decalage = random.Random(0)  # petit décalage vertical pour que les points ne se superposent pas
    for ax, (nom, parties) in zip(axes, resultats.items()):
        style_axes(ax)
        for graine, tours, gagnante, rouges in parties:
            if gagnante is None:
                continue  # pas de consensus : rien à placer
            y = (1 if gagnante == jeu.ROUGE else 0) + decalage.uniform(-0.17, 0.17)
            ax.scatter(rouges, y, s=55, color=COULEUR_TEESHIRT[gagnante], alpha=0.75,
                       edgecolor="white", linewidth=0.8)
        ax.axvline(jeu.NB_AGENTS / 2, color="#8c8c8c", linewidth=1.2, linestyle=(0, (4, 3)))
        ax.set_yticks([0, 1])
        ax.set_yticklabels(["le bleu gagne", "le rouge gagne"], fontsize=12, color=ENCRE)
        ax.set_ylim(-0.55, 1.55)
        ax.set_xlabel("nombre de rouges au départ (sur 100)", color=ENCRE_DOUCE, fontsize=11.5)

        ax.set_title(NOM_REGLE[nom],
                     loc="left", fontsize=12.5, color=ENCRE, fontweight="bold")
        nb_sans_consensus = sum(1 for p in parties if p[2] is None)
        if nb_sans_consensus == len(parties):
            ax.text(0.5, 0.5, f"aucune partie n'a atteint le consensus\n(0 sur {len(parties)})",
                    transform=ax.transAxes, ha="center", va="center", fontsize=13, color=ENCRE_DOUCE)
        ax.text(jeu.NB_AGENTS / 2 - 0.4, 1.47, "plus de bleus au départ", ha="right", va="top",
                fontsize=10, color=ENCRE_DOUCE)
        ax.text(jeu.NB_AGENTS / 2 + 0.4, 1.47, "plus de rouges au départ", ha="left", va="top",
                fontsize=10, color=ENCRE_DOUCE)

    fig.tight_layout()
    fig.savefig(fichier, dpi=150, facecolor="white")
    plt.close(fig)


# ----------------------------------------------------------------------------
# 4. Graphique 2 : nombre de tours avant consensus, pour chaque graine
# ----------------------------------------------------------------------------
def graphique_duree(resultats, fichier):
    fig, ax = plt.subplots(figsize=(12, 5.4))
    for cote in ("top", "right"):
        ax.spines[cote].set_visible(False)
    for cote in ("left", "bottom"):
        ax.spines[cote].set_color("#b3b3b3")
    ax.tick_params(colors=ENCRE_DOUCE, labelsize=11)
    ax.grid(axis="y", color=GRILLE, linewidth=0.8)
    ax.set_axisbelow(True)

    for nom, parties in resultats.items():
        graines = [p[0] for p in parties]
        tours = [p[1] for p in parties]
        mediane = statistics.median(tours)
        ax.scatter(graines, tours, s=32, color=COULEUR_REGLE[nom], alpha=0.75,
                   edgecolor="white", linewidth=0.6, label=NOM_REGLE[nom])
        ax.axhline(mediane, color=COULEUR_REGLE[nom], linewidth=1.8, zorder=1)
        ax.text(graines[-1], mediane, f"  médiane : {mediane:.0f} tours", va="center", ha="left",
                fontsize=11.5, color=ENCRE, fontweight="bold")

    ax.set_xlim(-2, max(p[0] for p in next(iter(resultats.values()))) + 40)
    ax.set_ylim(0, None)
    ax.set_xlabel("graine (une graine = une partie)", color=ENCRE_DOUCE, fontsize=11.5)
    ax.set_ylabel("tours avant consensus", color=ENCRE_DOUCE, fontsize=11.5)
    leg = ax.legend(loc="upper left", frameon=False, fontsize=12)
    for texte in leg.get_texts():
        texte.set_color(ENCRE)

    fig.tight_layout()
    fig.savefig(fichier, dpi=150, facecolor="white")
    plt.close(fig)


# ----------------------------------------------------------------------------
# 5. Le programme
# ----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Faire varier la graine")
    parser.add_argument("--nb-graines", type=int, default=200, help="graines 0 à nb-1")
    args = parser.parse_args()

    resultats = jouer_toutes_les_graines(range(args.nb_graines))
    resume_texte(resultats)
    graphique_depart_et_vainqueur(resultats, "graphique_1_depart_et_vainqueur.png")
    graphique_duree(resultats, "graphique_2_duree.png")
    print("\nImages écrites : graphique_1_depart_et_vainqueur.png, graphique_2_duree.png")


if __name__ == "__main__":
    main()