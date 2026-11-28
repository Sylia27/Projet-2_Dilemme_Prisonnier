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
## Relancer le jeu de l'étpae 1 
- python jeu_tee_shirt.py --regle majorite --graine 42
- python jeu_tee_shirt.py --regle recompense --graine 42
- python jeu_tee_shirt.py --regle majorite --graine 42 --trace 
### Résultats:
![Capture d'écran qui montre le résultat du jeu avec les 2 régles différentes graine=42](Result_Part_1_graine_42.png)
![Capture d'écran qui montre le résultat du jeu avec les 2 régles différentes graine=4](Resulet_Part_1_graine_4.png)

Si on se base uniquement sur ces résultats, on constate que la couleur dominante au départ l'emporte toujours et que la régle "majorité simple" converge plus rapidement . Nous allons donc faire varier la graine de 0 à 1000 pour mieux observer son effet sur les résultats.
 ![Nuage de points qui montre la couleur gagnante selon le nombre de rouges au départ pour les 2 régles de jeu](graphique_1_depart_et_vainqueur.png)
 Ce graphique place chacune des 1000 parties (une par graine, de 0 à 999) selon le nombre de rouges au départ (horizontalement) et la couleur qui a fini par l'emporter (en haut le rouge, en bas le bleu), pour les deux règles. On constate que les points rouges sont presque tous à droite de la ligne des 50 rouges et les bleus à gauche, avec quelques exceptions près de l'équilibre. La couleur majoritaire au départ gagne 838 parties sur 929 avec la majorité simple (90 %) et 773 sur 929 avec la récompense cumulée (83 %), les 71 départs à 50/50 étant exclus. Rouge et bleu gagnent à peu près autant (506/494 et 497/503). On en conclut que le départ oriente le résultat, sans qu'aucune couleur soit favorisée en elle-même, et que le hasard des rencontres décide surtout quand le départ est presque équilibré.
 ![Nuage de points qui montre le nombre de tours nécessaires pour arriver à un consensus selon la valeu de la graine](graphique_2_duree.png)
 Ce graphique place chaque graine (horizontalement) selon le nombre de tours nécessaires pour que les 100 agents portent la même couleur (verticalement), avec un nuage par règle et une ligne pour la médiane. On constate que les 1000 parties convergent pour les deux règles, avec une médiane de 17 tours pour la majorité simple (maximum 41) contre 46 pour la récompense cumulée (maximum 178), et que les points ne montent ni ne descendent quand la graine augmente. On en conclut que la majorité simple converge plus vite et de façon plus régulière que la récompense cumulée, et que le numéro de la graine n'a aucun effet sur la durée.

## Partie 2 
# Protocole:
le même qu'à la premiére étape avec les 2 régles suivantes en plus.
**Régles ajoutées**:
**Copier le dernier partenaire**:
l'agent regarde la derniére ligne de sa mémoire et prends la couleur du partenaire donc seul le dernier tour compte.Je suppose qu'elle convergera moins vite que la majorité simple.
**Majorité pondérée par la récence**:
le même principe que pour la majorité simple mais plus le partenaire recontré est récent plus il compte.La rencontre la plus récente pése 5, la précedente 4 puis 3,2 et 1 pour la plus ancienne.En cas d'égalité on tire au hasard. Je suppose qu'elle convegera plus rapidement que la plus forte récompense cumulée.
Exemple:mémoire du plus ancien au plus récent = [rouge,rouge,rouge,bleu,bleu]
pour le rouge : 1+2+3=6
pour le bleu: 4+5=9
l'agent prendra alors le bleu. 
# Résultats
![Resultats des 2 nouvelles régles avec graine = 42](Result_part_2.png)
La régle "copier le dernier partenaire" ne converge jamais le nombre des rouges au départ et des bleus ne change jamais au fil des 1000 tours. Comme on copie le dernier partenaire chaque paire rouge et bleu échange ses couleuurs  et dans les paires de la même couleur rien ne change ce qui fait que le total ne change jamais.

### Comparaison des 4 règles sur 1000 graines (0 à 999)
Commande : `python experience_etape2.py`

| | Majorité simple | Récompense cumulée | Copie du dernier | Majorité pondérée |
|---|---|---|---|---|
| Parties qui convergent | 1000/1000 | 1000/1000 | 0/1000 | 1000/1000 |
| Tours (médiane, min, max) | 17, 8, 41 | 46, 15, 178 | aucun consensus | 16, 8, 49 |
| La couleur dominante au départ gagne | 838/929 (90 %) | 773/929 (83 %) | sans objet | 874/929 (94 %) |
| Rouge / bleu gagnent | 506 / 494 | 497 / 503 | sans objet | 521 / 479 |

![Couleur gagnante selon le nombre de rouges au départ, 4 règles](graphique_3_depart_et_vainqueur_etape2.png)

**Ce que représente le graphique:** Chaque point est une partie (une graine). Horizontalement, le nombre de rouges au départ ; en haut, les parties gagnées par le rouge, en bas celles gagnées par le bleu. Un panneau par règle.

**Ce qu'on constate:** Pour la majorité simple, la récompense cumulée et la majorité pondérée, les points rouges sont presque tous à droite de la ligne des 50 et les bleus à gauche. La couleur dominante au départ gagne 90 %, 83 % et 94 % des parties. Les exceptions sont proches de la ligne : le plus grand avantage de départ renversé est de 5 agents (sur 50) pour la majorité simple, 7 pour la récompense, 3 pour la majorité pondérée. Le panneau de la copie du dernier est vide, car aucune partie n'atteint le consensus.

**Ce qu'on conclut:** Quelle que soit la règle qui converge, c'est le départ qui oriente le résultat, et le hasard décide surtout près de l'équilibre. Aucune couleur n'est favorisée en soi. La majorité pondérée est un peu plus fidèle au départ que la majorité simple, et la récompense cumulée l'est moins.

![Nombre de tours avant consensus selon la graine, 4 règles](graphique_4_duree_etape2.png)

**Ce que représente le graphique:** Chaque point est une graine : le nombre de tours nécessaires pour que les 100 agents portent la même couleur, avec la médiane en trait plein. Les quatre panneaux ont la même échelle verticale. Les croix en haut du panneau de la copie du dernier signalent les parties sans consensus en 1000 tours.

**Ce qu'on constate:** La majorité simple (médiane 17) et la majorité pondérée (médiane 16) sont rapides et regroupées. La récompense cumulée est plus lente et plus dispersée (médiane 46, jusqu'à 178 tours). La copie du dernier n'a que des croix : 1000 parties sur 1000 sans consensus. Dans aucun panneau les points ne montent ni ne descendent avec le numéro de la graine.

**Ce qu'on conclut:** La majorité pondérée et la majorité simple vont à peu près aussi vite, et beaucoup plus vite que la récompense cumulée. Pour la sûreté : 1000/1000 pour les trois règles qui utilisent plusieurs rencontres, 0/1000 pour la copie du dernier. La graine n'a pas d'effet sur la durée.

### Prédictions et résultats
- Copie du dernier : « elle convergera moins vite que la majorité simple » → infirmée. Elle ne converge jamais.
- Majorité pondérée : « elle convergera plus rapidement que la récompense cumulée » → confirmée (médiane 16 contre 46, maximum 49 contre 178).
## Partie 3 : modifier le jeu

### Modifications retenues et justification
- **Têtus** : si on met des têtus de couleurs différentes, le consensus est impossible, donc tous les têtus sont rouges. On observe ainsi si une minorité têtue entraîne tous les autres vers sa couleur.
- **Mémoire** : la mémoire est le paramètre dont dépendent toutes nos règles de mise à jour ; on regarde à quel point sa taille change l'issue du jeu.


### Protocole
- Règles testées : majorité simple, récompense cumulée, majorité pondérée (la copie du dernier est exclue : elle ne converge jamais).
- Têtus : proportions 0 % (référence = étape 2), 5 %, 10 %, 20 % ; tous rouges, ils ne changent jamais ; consensus = tous les agents portent la même couleur (donc le rouge).
- Mémoire : longueurs 1, 3, 5 (valeur de base) et 10.
- Graines : 0 à 999 (mêmes graines pour toutes les valeurs) ; tours maximum : 1000.
- Mesures : taux de parties qui convergent, médiane du nombre de tours (sur les parties qui convergent).
- Commande : `python experience_etape3.py`

### Prédictions 
**Têtus**
- Quand la proportion de têtus augmente, le nombre de tours va diminuer, parce que les rouges sont plus nombreux dès le départ et que les têtus tirent les autres vers le rouge.
- Les têtus feront gagner le rouge, mais pas dans toutes les parties : avec 5 %, quand le bleu domine nettement au départ, un agent bleu voit très peu de partenaires rouges et ne change pas. Je m'attends donc à ce qu'une partie des parties ne converge pas en 1000 tours et à ce que le taux de convergence monte avec la proportion de têtus .
- Selon la règle : la majorité pondérée est la plus fidèle au départ (94 % à l'étape 2), donc la moins capable de retourner une majorité bleue , plus de parties sans consensus avec peu de têtus. La récompense cumulée, moins fidèle au départ (83 %), devrait laisser plus de chance aux têtus.

**Mémoire**
- Mémoire courte (3) : la convergence prendra plus de temps, parce que les agents agissent de façon plus aléatoire : ils décident à partir de peu de rencontres.
- Mémoire longue (10) : la décision est plus stable, parce que l'agent garde un long historique, mais il s'adapte plus lentement. Je suppose que 5 est un bon compromis et que les écarts restent modérés.
- Mémoire de 1 : avec la majorité simple et la majorité pondérée, l'agent copie son dernier partenaire (le seul souvenir). Je m'attends donc au même résultat que la régle copie du dernier car chaque paire mixte échange ses couleurs. Avec la récompense cumulée, si l'agent a gagné il garde sa couleur, et s'il a perdu c'est une égalité (0 à 0), donc un tirage au hasard  je m'attends donc à ce que cette règle converge lentement.
- Selon la règle : la majorité pondérée donne peu de poids aux vieux souvenirs, donc allonger la mémoire devrait lui changer peu de chose.

### Résultats
Commande : `python experience_etape3.py` (graines 0 à 999, 3 règles, parties limitées à 1000 tours).
Les médianes sont calculées sur les parties qui convergent.

**Têtus (tous rouges, ils ne changent jamais)**
![Resultats avec tetus](rslt_tetus.png)
![Resultats mémoire](rslt_memoire.png)
| Proportion de têtus | Majorité simple | Récompense cumulée | Majorité pondérée |
|---|---|---|---|
| 0 % | 1000/1000, médiane 17 | 1000/1000, médiane 46 | 1000/1000, médiane 16 |
| 5 % | 951/1000, médiane 14 | 758/1000, médiane 41 | 981/1000, médiane 12 |
| 10 % | 1000/1000, médiane 11 | 936/1000, médiane 36 | 1000/1000, médiane 10 |
| 20 % | 1000/1000, médiane 8 | 999/1000, médiane 27 | 1000/1000, médiane 7 |

![Têtus : taux de convergence et médiane des tours](graphique_5_tetus.png)

**Mémoire (sans têtus)**

| Longueur de la mémoire | Majorité simple | Récompense cumulée | Majorité pondérée |
|---|---|---|---|
| 1 | 0/1000 | 993/1000, médiane 206 | 0/1000 |
| 3 | 1000/1000, médiane 18 | 1000/1000, médiane 26 | 1000/1000, médiane 26 |
| 5 (base) | 1000/1000, médiane 17 | 1000/1000, médiane 46 | 1000/1000, médiane 16 |
| 10 | 1000/1000, médiane 19 | 977/1000, médiane 260 | 1000/1000, médiane 15 |

![Mémoire : taux de convergence et médiane des tours](graphique_6_memoire.png)

### Comparaison avec les prédictions

**Têtus**
- « Le nombre de tours diminue quand la proportion de têtus augmente » : confirmée pour les trois règles (par exemple 46 → 27 tours pour la récompense cumulée entre 0 % et 20 %).
- « Avec peu de têtus, une partie des parties ne converge pas, et le taux remonte avec la proportion » : confirmée. À 5 %, seules 76 % des parties convergent pour la récompense cumulée ; à 20 %, presque toutes convergent. À 0 % le taux vaut 100 % parce que le consensus peut se faire vers le rouge ou le bleu ; avec des têtus rouges, seul le rouge est possible.
- « La majorité pondérée est la plus sensible, la récompense cumulée laisse plus de chance aux têtus » : infirmée. C'est la récompense cumulée qui bloque le plus (76 % à 5 %), contre 95 % pour la majorité simple et 98 % pour la majorité pondérée.
- Explication possible: un agent bleu qui n'a jamais porté le rouge a 0 point pour le rouge. La récompense cumulée ne le fait changer que si le bleu ne lui a rien rapporté sur toute sa mémoire, ce qui est plus rare que « 3 partenaires rouges sur 5 » pour les majorités.


**Mémoire**
- « Mémoire courte (3) : plus lent » : confirmée seulement pour la majorité pondérée (16 → 26 tours). Pour la majorité simple, l'écart est négligeable (17 → 18). Pour la récompense cumulée, c'est l'inverse : elle devient plus rapide (46 → 26).
- « Mémoire longue (10) : plus stable mais plus lente à s'adapter, écarts modérés » : confirmée pour la majorité simple (17 → 19) et la majorité pondérée (16 → 15), qui changent peu. Infirmée pour la récompense cumulée : l'écart est énorme (46 → 260 tours) et 23 parties sur 1000 ne convergent pas en 1000 tours.
- « Mémoire de 1 : la majorité simple et la majorité pondérée se comportent comme la copie du dernier, donc jamais de consensus » : confirmée (0/1000 pour les deux). « La récompense cumulée converge, lentement » : confirmée (993/1000, médiane 206). La partie « la couleur gagnante ressemble à un tirage au sort » n'a pas été mesurée.
- « La majorité pondérée change peu quand on allonge la mémoire » : confirmée (16 → 15 entre 5 et 10).

**Explications possibles**
- Majorité pondérée avec une mémoire de 3 : les poids 3, 2, 1 totalisent 6 (un nombre pair), donc une égalité (3 contre 2 + 1) arrive souvent et déclenche un tirage au hasard. Avec 5 tours (15 points) ou 10 tours (55 points), les totaux sont impairs . Cela expliquerait pourquoi seule la majorité pondérée devient nettement plus lente à 3.
- Récompense cumulée avec une mémoire longue : les gains s'accumulent sur 10 tours, donc un agent garde longtemps une couleur qui lui a rapporté des points, même si elle ne marche plus. Avec une mémoire courte, il oublie vite et change plus facilement.
