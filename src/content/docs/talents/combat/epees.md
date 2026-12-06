---
title: "Épées"
description: "Épées : le combat rapide et précis, à l’épée. Compétences, niveaux de déblocage et expérience."
sidebar:
  order: 1
---

<!-- Page générée par generators/gen_talents.py depuis la config du serveur ; ne pas l'éditer à la main. -->

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_sword.png" alt="Épées" title="Épées" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le combat rapide et précis, à l’épée.</p>
<dl>
<div><dt>Progresser</dt><dd>Infliger des dégâts avec une épée.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétence-active">Attaque déchirante</a></dd></div>
<div><dt>Commande</dt><dd><code>/swords</code></dd></div>
<div><dt>Favori de</dt><dd><a href="/adorations/fritegirl/">Fritegirl</a></dd></div>
</dl>
</div>
</div>

## Compétences

| Compétence | Effet | Niveau de déblocage |
| --- | --- | ---: |
| **Attaque déchirante** (compétence active) | Frappe tout ce qui vous entoure et fait saigner les ennemis. | 5 |
| **Poignarder** | Ajoute des dégâts à vos coups. | 75 (2 rangs) |
| **Hémorragie** | Fait saigner la cible, qui perd de la vie pendant quelques secondes. | 1 (4 rangs) |
| **Contre-attaque** | Renvoie une partie des dégâts reçus à l'attaquant. | 20 |
| **Dépassement des limites** | Dégâts supplémentaires contre les joueurs. | 10 (10 rangs) |

## Compétence active

Prenez l'outil du talent en main et faites un **clic droit** : vous préparez la compétence. Frappez ensuite une créature ou cassez un bloc dans les secondes qui suivent pour la déclencher. Voir la [présentation des talents](/talents/#compétences-actives).

## Progression

### Hémorragie

Chaque coup a une chance d'infliger une hémorragie de 5 secondes : la cible perd de la vie deux fois par seconde, sans tenir compte de l’armure, mais sans pouvoir en mourir.

| Rang | Niveau | Chance par coup | Dégâts par tic (monstres) | Dégâts par tic (joueurs) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 15 % | 0,5 | 0,1 |
| 2 | 15 | 33 % | 0,75 | 0,15 |
| 3 | 75 | 40 % | 0,9 | 0,2 |
| 4 | 90 | 66 % | 1 | 0,3 |

### Poignarder

Dégâts ajoutés à chaque coup d’épée.

| Rang | Niveau | Dégâts bonus |
| ---: | ---: | ---: |
| 1 | 75 | 2,5 |
| 2 | 100 | 4 |

### Contre-attaque

Quand vous recevez un coup au corps à corps, vous avez une chance de renvoyer 50 % des dégâts à l’attaquant.

| Compétence | Niv. 10 | Niv. 25 | Niv. 50 | Niv. 75 | Niv. 100 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Chance de contre-attaque | — | 7,5 % | 15 % | 22,5 % | 30 % |

### Dépassement des limites
Tous les 10 niveaux, vos coups font un peu plus de dégâts **contre les joueurs** (10 paliers, de 10 à 100). Sans effet contre les créatures.

## Expérience

Chaque coup qui touche une créature rapporte de l’expérience : **points de vie enlevés × multiplicateur de la créature × 10**. Le détail par créature est sur la page [Expérience au combat](/talents/combat/experience-combat/).

Les créatures issues d’un générateur de monstres, d’un œuf de ponte ou d’un portail du Nether ne rapportent aucune expérience.
