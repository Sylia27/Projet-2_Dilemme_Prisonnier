
import argparse
import random


NB_AGENTS = 100        
TAILLE_MEMOIRE = 5     
TOURS_MAX = 1000       

ROUGE = "rouge"
BLEU = "bleu"


# ----------------------------------------------------------------------------
# 1. Un agent : une couleur et une mémoire
# ----------------------------------------------------------------------------
class Agent:
    def __init__(self, couleur):
        self.couleur = couleur
        #  triplet : (ma couleur, couleur du partenaire, gain)
        self.memoire = []

    def retenir(self, couleur_partenaire, gain):
        """Ajoute le tour qui vient d'être joué et oublie le plus ancien si c'est plein"""
        self.memoire.append((self.couleur, couleur_partenaire, gain))
        if len(self.memoire) > TAILLE_MEMOIRE:
            self.memoire.pop(0)


# ----------------------------------------------------------------------------
# 2. Les deux règles de mise à jour : de la mémoire vers une couleur
#    En cas d'égalité, l'agent tire sa couleur au hasard.
# ----------------------------------------------------------------------------
def regle_majorite(agent):
    """Majorité simple """
    couleurs_vues = [partenaire for (_, partenaire, _) in agent.memoire]
    nb_rouge = couleurs_vues.count(ROUGE)
    nb_bleu = couleurs_vues.count(BLEU)

    if nb_rouge > nb_bleu:
        return ROUGE
    if nb_bleu > nb_rouge:
        return BLEU
    return random.choice([ROUGE, BLEU])  # en cas d'égalité


def regle_recompense(agent):
    """Plus forte récompense cumulée """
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
    return random.choice([ROUGE, BLEU])  # en cas d'égalité


REGLES = {"majorite": regle_majorite, "recompense": regle_recompense}


# ----------------------------------------------------------------------------
# 3. Un tour de jeu : former les paires, calculer les gains, mettre à jour
# ----------------------------------------------------------------------------
def jouer_un_tour(agents, regle):
    # a) Paires au hasard -> on mélange la liste puis on prend les agents deux par deux
    random.shuffle(agents)
    for i in range(0, len(agents), 2):
        agent_a, agent_b = agents[i], agents[i + 1]

        # b) Gain : 1 si les deux portent la même couleur 0 sinon 
        gain = 1 if agent_a.couleur == agent_b.couleur else 0

        # c) Chacun retient ce qu'il a vu
        agent_a.retenir(agent_b.couleur, gain)
        agent_b.retenir(agent_a.couleur, gain)

    # d) Mise à jour SIMULTANÉE : on calcule toutes les nouvelles couleurs d'abord,
    #    puis on les applique, pour que personne ne profite des changements des autres
    nouvelles_couleurs = [regle(agent) for agent in agents]
    for agent, couleur in zip(agents, nouvelles_couleurs):
        agent.couleur = couleur


def tout_le_monde_pareil(agents):
    return len({agent.couleur for agent in agents}) == 1


# ----------------------------------------------------------------------------
# 4. Une partie complète
# ----------------------------------------------------------------------------
def jouer_une_partie(regle, graine, trace=False):
    """Joue jusqu'au consensus. Renvoie (nombre de tours, couleur gagnante, nb de rouges au départ).
    Si le consensus n'est pas atteint avant TOURS_MAX : (None, None, nb de rouges au départ)."""
    random.seed(graine)  # la graine fixe tout le hasard de la partie
    agents = [Agent(random.choice([ROUGE, BLEU])) for _ in range(NB_AGENTS)]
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
# 5. Le programme : lire les arguments, jouer, afficher
# ----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Jeu du tee-shirt")
    parser.add_argument("--regle", choices=REGLES, required=True)
    parser.add_argument("--graine", type=int, required=True, help="fixe le hasard de la partie")
    parser.add_argument("--trace", action="store_true", help="affiche chaque tour")
    args = parser.parse_args()

    tours, gagnante, rouges_au_depart = jouer_une_partie(REGLES[args.regle], args.graine, args.trace)

    print(f"Règle : {args.regle} | graine : {args.graine}")
    print(f"Au départ : {rouges_au_depart} rouges, {NB_AGENTS - rouges_au_depart} bleus")
    if tours is None:
        print(f"Pas de consensus après {TOURS_MAX} tours.")
    else:
        print(f"Consensus au tour {tours} : tout le monde est {gagnante}.")


if __name__ == "__main__":
    main()