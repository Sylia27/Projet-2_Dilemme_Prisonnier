## Partie 1
### Le protocole:
Population : 100 agents (nombre pair pour que tout le monde ait un partenaire).
Départ : chaque agent reçoit sa couleur (rouge ou bleu) au hasard, une chance sur deux, et une mémoire vide.
A chaque tour, on tire au hasard un appariement complet (on mélange les agents, puis on les prend deux par deux).
Gain : vaut 1 si les partenaire entre eux portent la même couleur 0 sinon. 
Les deux membres d'une paire reçoivent le même gain.
Un agent ne voit que la couleur de son partenaire, pas le reste de la population.
Mémoire : Pour chacun des 5 derniers tours, l'agent garde (sa couleur, la couleur du partenaire, le gain). Au-delà, le plus ancien est oublié.
Mise à jour simultanée: À la fin du tour, toutes les nouvelles couleurs sont calculées à partir des anciennes puis appliquées d'un coup.
Égalité : si la règle ne peut pas trancher,l'agent tire sa nouvelle couleur au hasard.
Nombre maximal de tours : 1000.
Nous testons d'abord les 2 régles avec la même graine et on la fera varier par la suite.
**Valeurs des paramètres et raison de chaque choix**

| Paramètre | Valeur | Raison |
|---|---|---|
| Population N | 100 | Assez grand pour que le hasard se moyenne, assez petit pour des simulations rapides. |
| Mémoire | 5 tours | Assez courte pour réagir vite, assez longue pour ne pas changer d'avis à chaque tour.|
| Tours maximum | 1000 | Large pour ne pas couper une partie qui converge lentement |
|Égalité | tirage au hasard | Ne favorise aucune couleur  et permet d'essayer l'autre couleur si elle marche mieux ! |
| Mise à jour | simultanée | Aucun agent n'est avantagé par son ordre de passage|


**Règle 1 : majorité simple** 
 L'agent compte les couleurs de ses partenaires dans sa mémoire et prend la plus fréquente.Elle devrait bien marcher dès qu'une couleur domine.Elle devrait mal marcher si la population est très équilibrée au départ, ou si la mémoire est longue.

**Règle 2 : plus forte récompense cumulée** 
L'agent additionne les gains obtenus avec chaque couleur qu'il a portée dans sa mémoire et prend la couleur qui a le plus rapporté. En cas d'égalité, il tire au hasard.
Elle devrait bien marcher quand l'agent a porté les deux couleurs récemment.Elle devrait mal marcher quand l'agent n'a porté qu'une couleur, car il ne sait rien de l'autre elle vaut 0 point par défaut. Un agent qui perd à chaque tour a alors 0 point partout (égalité), et c'est le tirage au hasard qui le fait essayer l'autre couleur.
### Résultats:
![Capture d'écran qui montre le résultat du jeu avec les 2 régles différentes graine=42](Result_Part_1_graine_42.png)
![Capture d'écran qui montre le résultat du jeu avec les 2 régles différentes graine=4](Resulet_Part_1_graine_4.png)

Si on se base uniquement sur ces résultats, on constate que la couleur dominante au départ l'emporte toujours et que la régle "majorité simple" converge plus rapidement . Nous allons donc faire varier la graine de 0 à 1000 pour mieux observer son effet sur les résultats.
 ![Nuage de points qui montre la couleur gagnante selon le nombre de rouges au départ pour les 2 régles de jeu](graphique_1_depart_et_vainqueur.png)
 Ce graphique place chacune des 1000 parties (une par graine, de 0 à 999) selon le nombre de rouges au départ (horizontalement) et la couleur qui a fini par l'emporter (en haut le rouge, en bas le bleu), pour les deux règles. On constate que les points rouges sont presque tous à droite de la ligne des 50 rouges et les bleus à gauche, avec quelques exceptions près de l'équilibre. La couleur majoritaire au départ gagne 838 parties sur 929 avec la majorité simple (90 %) et 773 sur 929 avec la récompense cumulée (83 %), les 71 départs à 50/50 étant exclus. Rouge et bleu gagnent à peu près autant (506/494 et 497/503). On en conclut que le départ oriente le résultat, sans qu'aucune couleur soit favorisée en elle-même, et que le hasard des rencontres décide surtout quand le départ est presque équilibré.
 ![Nuage de points qui montre le nombre de tours nécessaires pour arriver à un consensus selon la valeu de la graine](graphique_2_duree.png)
 Ce graphique place chaque graine (horizontalement) selon le nombre de tours nécessaires pour que les 100 agents portent la même couleur (verticalement), avec un nuage par règle et une ligne pour la médiane. On constate que les 1000 parties convergent pour les deux règles, avec une médiane de 17 tours pour la majorité simple (maximum 41) contre 46 pour la récompense cumulée (maximum 178), et que les points ne montent ni ne descendent quand la graine augmente. On en conclut que la majorité simple converge plus vite et de façon plus régulière que la récompense cumulée, et que le numéro de la graine n'a aucun effet sur la durée.

