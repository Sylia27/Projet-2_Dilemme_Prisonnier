
import argparse
import random

# ----------------------------------------------------------------------------
# 1. Les paramètres du jeu
# ----------------------------------------------------------------------------
NB_AGENTS = 100        
TAILLE_MEMOIRE = 5     
TOURS_MAX = 1000       

ROUGE = "rouge"
BLEU = "bleu"


# ----------------------------------------------------------------------------
# 2. Un agent : une couleur et une mémoire
# ----------------------------------------------------------------------------
class Agent:
    def __init__(self, couleur, taille_memoire=TAILLE_MEMOIRE, tetu=False):
        self.couleur = couleur
        self.taille_memoire = taille_memoire  # étape 3 : peut varier d'une partie à l'autre
        self.tetu = tetu                      # étape 3 : un têtu ne change jamais de couleur
        # Chaque souvenir est un triplet : (ma couleur, couleur du partenaire, gain)
        self.memoire = []

    def retenir(self, couleur_partenaire, gain):
        """Ajoute le tour qui vient d'être joué ; oublie le plus ancien si c'est plein."""
        self.memoire.append((self.couleur, couleur_partenaire, gain))
        if len(self.memoire) > self.taille_memoire:
            self.memoire.pop(0)


# ----------------------------------------------------------------------------
# 3. Les deux règles de mise à jour : de la mémoire vers une couleur
#    En cas d'égalité, l'agent tire sa couleur au hasard.
# ----------------------------------------------------------------------------
def regle_majorite(agent):
    """Majorité simple : on prend la couleur que les partenaires portaient le plus souvent."""
    couleurs_vues = [partenaire for (_, partenaire, _) in agent.memoire]
    nb_rouge = couleurs_vues.count(ROUGE)
    nb_bleu = couleurs_vues.count(BLEU)

    if nb_rouge > nb_bleu:
        return ROUGE
    if nb_bleu > nb_rouge:
        return BLEU
    return random.choice([ROUGE, BLEU])  # égalité


def regle_recompense(agent):
    """Plus forte récompense cumulée : on prend la couleur qui m'a rapporté le plus de points."""
    gain_rouge = 0
    gain_bleu = 0
    for (ma_couleur, _, gain) in agent.memoire:
        if ma_couleur == ROUGE:
            gain_rouge += gain
        else:
            gain_bleu += gain

    if gain_rouge > gain_bleu:
        return ROUGE
    if gain_bleu > gain_rouge:
        return BLEU
    return random.choice([ROUGE, BLEU])  # égalité


# ----------------------------------------------------------------------------
# 3 bis. Les deux règles de l'étape 2 (absentes du cours)
# ----------------------------------------------------------------------------
def regle_copie_dernier(agent):
    """Copie du dernier partenaire : on prend la couleur de la dernière personne rencontrée."""
    ma_couleur, couleur_partenaire, gain = agent.memoire[-1]  # le souvenir le plus récent
    return couleur_partenaire


def regle_majorite_ponderee(agent):
    """Majorité pondérée par la récence : comme la majorité simple, mais un partenaire compte
    d'autant plus qu'il est récent. Le plus récent vaut taille_memoire points (5 par défaut),
    celui d'avant 4, ... et le plus ancien 1."""
    points_rouge = 0
    points_bleu = 0
    for age, (_, partenaire, _) in enumerate(reversed(agent.memoire)):  # age 0 = le plus récent
        poids = agent.taille_memoire - age
        if partenaire == ROUGE:
            points_rouge += poids
        else:
            points_bleu += poids

    if points_rouge > points_bleu:
        return ROUGE
    if points_bleu > points_rouge:
        return BLEU
    return random.choice([ROUGE, BLEU])  # égalité


REGLES = {
    "majorite": regle_majorite,
    "recompense": regle_recompense,
    "copie_dernier": regle_copie_dernier,
    "majorite_ponderee": regle_majorite_ponderee,
}


# ----------------------------------------------------------------------------
# 4. Un tour de jeu : former les paires, calculer les gains, mettre à jour
# ----------------------------------------------------------------------------
def jouer_un_tour(agents, regle):
    # a) Paires au hasard : on mélange la liste, puis on prend les agents deux par deux.
    random.shuffle(agents)
    for i in range(0, len(agents), 2):
        agent_a, agent_b = agents[i], agents[i + 1]

        # b) Gain : 1 si les deux portent la même couleur, 0 sinon (pour les deux).
        gain = 1 if agent_a.couleur == agent_b.couleur else 0

        # c) Chacun retient ce qu'il a vu.
        agent_a.retenir(agent_b.couleur, gain)
        agent_b.retenir(agent_a.couleur, gain)

    # d) Mise à jour SIMULTANÉE : on calcule toutes les nouvelles couleurs d'abord,
    #    puis on les applique, pour que personne ne profite des changements des autres.
    #    (étape 3 : un agent têtu garde sa couleur, sa règle n'est pas appelée)
    nouvelles_couleurs = [agent.couleur if agent.tetu else regle(agent) for agent in agents]
    for agent, couleur in zip(agents, nouvelles_couleurs):
        agent.couleur = couleur


def tout_le_monde_pareil(agents):
    return len({agent.couleur for agent in agents}) == 1


# ----------------------------------------------------------------------------
# 5. Une partie complète
# ----------------------------------------------------------------------------
def jouer_une_partie(regle, graine, trace=False, nb_tetus=0, taille_memoire=TAILLE_MEMOIRE):
    """Joue jusqu'au consensus. Renvoie (nombre de tours, couleur gagnante, nb de rouges au départ).
    Si le consensus n'est pas atteint avant TOURS_MAX : (None, None, nb de rouges au départ).

    Étape 3 :
    - nb_tetus : les nb_tetus premiers agents sont têtus ET rouges : ils ne changent jamais de couleur.
    - taille_memoire : nombre de tours dont chaque agent se souvient.
    Avec les valeurs par défaut (0 têtu, mémoire de 5), c'est exactement le jeu des étapes 1 et 2."""
    random.seed(graine)  # la graine fixe tout le hasard de la partie
    couleurs = [random.choice([ROUGE, BLEU]) for _ in range(NB_AGENTS)]  # même tirage qu'avant
    agents = []
    for i, couleur in enumerate(couleurs):
        if i < nb_tetus:
            agents.append(Agent(ROUGE, taille_memoire, tetu=True))
        else:
            agents.append(Agent(couleur, taille_memoire))
    rouges_au_depart = sum(1 for agent in agents if agent.couleur == ROUGE)

    for tour in range(1, TOURS_MAX + 1):
        jouer_un_tour(agents, regle)

        if trace:
            nb_rouge = sum(1 for agent in agents if agent.couleur == ROUGE)
            print(f"tour {tour:4d} : {nb_rouge:3d} rouges, {NB_AGENTS - nb_rouge:3d} bleus")

        if tout_le_monde_pareil(agents):
            return tour, agents[0].couleur, rouges_au_depart

    return None, None, rouges_au_depart


# ----------------------------------------------------------------------------
# 6. Le programme : lire les arguments, jouer, afficher
# ----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Jeu du tee-shirt")
    parser.add_argument("--regle", choices=REGLES, required=True)
    parser.add_argument("--graine", type=int, required=True, help="fixe le hasard de la partie")
    parser.add_argument("--trace", action="store_true", help="affiche chaque tour")
    parser.add_argument("--tetus", type=int, default=0,
                        help="étape 3 : pourcentage d'agents têtus (rouges, ne changent jamais)")
    parser.add_argument("--memoire", type=int, default=TAILLE_MEMOIRE,
                        help="étape 3 : nombre de tours dont chaque agent se souvient")
    args = parser.parse_args()

    nb_tetus = round(NB_AGENTS * args.tetus / 100)
    tours, gagnante, rouges_au_depart = jouer_une_partie(
        REGLES[args.regle], args.graine, args.trace, nb_tetus, args.memoire)

    print(f"Règle : {args.regle} | graine : {args.graine} | têtus : {nb_tetus} | mémoire : {args.memoire}")
    print(f"Au départ : {rouges_au_depart} rouges, {NB_AGENTS - rouges_au_depart} bleus")
    if tours is None:
        print(f"Pas de consensus après {TOURS_MAX} tours.")
    else:
        print(f"Consensus au tour {tours} : tout le monde est {gagnante}.")


if __name__ == "__main__":
    main()