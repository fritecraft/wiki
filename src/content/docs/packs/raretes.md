---
title: "Raretés"
description: "La rareté des objets de Fritecraft : couleurs, paliers et règles."
---

<!-- Page écrite à la main d'après les règles d'affichage décidées par John (code/friteloot/STYLE.md). Icônes dans public/pages/raretes/. Styles : « Page Raretés » dans src/styles/fritecraft.css. -->

Chaque objet a une **rareté**, qui indique sa valeur et la difficulté à l'obtenir. Elle se lit d'un coup d'œil à la **couleur de son nom**. À partir d'Exquis, elle est aussi écrite en bas de la description, après le type de l'objet : « Épée · Exquis ».

Tous les objets suivent la même échelle, ceux du jeu de base comme ceux de Fritecraft : une épée en diamant fabriquée à l'établi est Exquise, comme une épée de Fritecraft du même niveau.

## L'échelle

<div class="fc-raretes">
<div class="fc-rarete" style="--fc-c:#7A7A7A"><b>Inutile</b><p>Ce qui ne vaut presque rien : outils et armes en bois ou en pierre, chair putréfiée.</p><span class="fc-exemples"><img src="/pages/raretes/wooden_sword.png" alt="Épée en bois" title="Épée en bois" width="32" height="32" loading="lazy"><img src="/pages/raretes/stone_pickaxe.png" alt="Pioche en pierre" title="Pioche en pierre" width="32" height="32" loading="lazy"><img src="/pages/raretes/rotten_flesh.png" alt="Chair putréfiée" title="Chair putréfiée" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#ECECEC"><b>Commun</b><p>La plupart des objets : équipement en fer, en or, en cuir ou en cuivre, minerais courants, nourriture de tous les jours.</p><span class="fc-exemples"><img src="/pages/raretes/iron_sword.png" alt="Épée en fer" title="Épée en fer" width="32" height="32" loading="lazy"><img src="/pages/raretes/iron_ingot.png" alt="Lingot de fer" title="Lingot de fer" width="32" height="32" loading="lazy"><img src="/pages/raretes/bread.png" alt="Pain" title="Pain" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#8FE39B"><b>Exquis</b><p>Diamant, aliments élaborés (gâteau, tarte à la citrouille), disques, livres enchantés, et tout objet commun enchanté par un joueur.</p><span class="fc-exemples"><img src="/pages/raretes/diamond_sword.png" alt="Épée en diamant" title="Épée en diamant" width="32" height="32" loading="lazy"><img src="/pages/raretes/diamond.png" alt="Diamant" title="Diamant" width="32" height="32" loading="lazy"><img src="/pages/raretes/cake.png" alt="Gâteau" title="Gâteau" width="32" height="32" loading="lazy"><img src="/pages/raretes/enchanted_book.png" alt="Livre enchanté" title="Livre enchanté" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#63B3FF"><b>Rare</b><p>Netherite, trident, masse, cœur de la mer, et les aliments spéciaux de Fritecraft.</p><span class="fc-exemples"><img src="/pages/raretes/netherite_sword.png" alt="Épée en netherite" title="Épée en netherite" width="32" height="32" loading="lazy"><img src="/pages/raretes/netherite_ingot.png" alt="Lingot de netherite" title="Lingot de netherite" width="32" height="32" loading="lazy"><img src="/pages/raretes/trident.png" alt="Trident" title="Trident" width="32" height="32" loading="lazy"><img src="/pages/raretes/heart_of_the_sea.png" alt="Cœur de la mer" title="Cœur de la mer" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#C78BFF"><b>Exotique</b><p>Les objets que l’on trouve rarement : élytres, pomme dorée, totem d’immortalité.</p><span class="fc-exemples"><img src="/pages/raretes/elytra.png" alt="Élytres" title="Élytres" width="32" height="32" loading="lazy"><img src="/pages/raretes/golden_apple.png" alt="Pomme dorée" title="Pomme dorée" width="32" height="32" loading="lazy"><img src="/pages/raretes/totem_of_undying.png" alt="Totem d’immortalité" title="Totem d’immortalité" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#FF8FD1"><b>Épique</b><p>Les trésors du jeu : pomme dorée enchantée, étoile du Nether, balise.</p><span class="fc-exemples"><img src="/pages/raretes/enchanted_golden_apple.png" alt="Pomme dorée enchantée" title="Pomme dorée enchantée" width="32" height="32" loading="lazy"><img src="/pages/raretes/nether_star.png" alt="Étoile du Nether" title="Étoile du Nether" width="32" height="32" loading="lazy"><img src="/pages/raretes/beacon.png" alt="Balise" title="Balise" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#FF6161"><b>Anormal</b><p>Des objets de Fritecraft hors du commun, très difficiles à obtenir.</p><span class="fc-exemples"></span></div>
<div class="fc-rarete" style="--fc-c:#FFC23D"><b>Légendaire</b><p>Les objets les plus puissants de Fritecraft, comme les armes légendaires.</p><span class="fc-exemples"></span></div>
</div>

Deux raretés sont à part, hors de l'échelle :

<div class="fc-raretes">
<div class="fc-rarete" style="--fc-c:#4FE0C8"><b>Unique</b><p>Les objets dont il n’existe qu’un exemplaire, ou presque : les trophées, comme l’œuf de dragon.</p><span class="fc-exemples"><img src="/pages/raretes/dragon_egg.png" alt="Œuf de dragon" title="Œuf de dragon" width="32" height="32" loading="lazy"></span></div>
<div class="fc-rarete" style="--fc-c:#FFE680"><b>Objet de quête</b><p>Les objets qui servent à une quête : gardez-les jusqu’à la fin de la quête.</p><span class="fc-exemples"></span></div>
</div>

## Ce qui change la rareté

- **Enchanter un objet** le fait monter d'un palier, jusqu'à Rare : un objet Inutile devient Commun, un objet Commun devient Exquis, un objet Exquis devient Rare. Un objet déjà Rare ou plus ne change pas.
- Les **livres enchantés** sont toujours Exquis, quels que soient leurs enchantements.
- Les enchantements d'origine d'un objet de Fritecraft ne comptent pas : sa rareté est déjà la bonne.
- **Renommer un objet** à l'enclume garde le nom choisi, qui prend la couleur de la rareté.

## Lire une description

<div class="fc-bulles">
<figure class="fc-bulle-cadre"><img src="/pages/raretes/wooden_sword.png" alt="Épée en bois" title="Épée en bois" width="48" height="48" loading="lazy"><div class="fc-infobulle"><span class="fc-titre-bulle" style="color:#7A7A7A">Épée en bois</span><span class="fc-vide"></span><span class="fc-gris">En main principale :</span><span class="fc-stat">4 Dégâts d’attaque</span><span class="fc-stat">1,6 Vitesse d’attaque</span><span class="fc-vide"></span><span class="fc-gris">Épée</span></div></figure>
<figure class="fc-bulle-cadre"><img src="/pages/raretes/iron_pickaxe.png" alt="Pioche en fer" title="Pioche en fer" width="48" height="48" loading="lazy"><div class="fc-infobulle"><span class="fc-titre-bulle" style="color:#8FE39B">Pioche en fer</span><span class="fc-gris">Efficacité III</span><span class="fc-gris">Solidité II</span><span class="fc-vide"></span><span class="fc-gris">En main principale :</span><span class="fc-stat">4 Dégâts d’attaque</span><span class="fc-stat">1,2 Vitesse d’attaque</span><span class="fc-vide"></span><span class="fc-gris">Pioche · <span style="color:#8FE39B">Exquis</span></span></div></figure>
<figure class="fc-bulle-cadre"><img src="/pages/raretes/netherite_sword.png" alt="Épée en netherite" title="Épée en netherite" width="48" height="48" loading="lazy"><div class="fc-infobulle"><span class="fc-titre-bulle" style="color:#63B3FF">Épée en netherite</span><span class="fc-gris">Tranchant V</span><span class="fc-vide"></span><span class="fc-gris">En main principale :</span><span class="fc-stat">8 Dégâts d’attaque</span><span class="fc-stat">1,6 Vitesse d’attaque</span><span class="fc-vide"></span><span class="fc-gris">Épée · <span style="color:#63B3FF">Rare</span></span></div></figure>
<figure class="fc-bulle-cadre"><img src="/pages/raretes/golden_carrot.png" alt="Carotte dorée" title="Carotte dorée" width="48" height="48" loading="lazy"><div class="fc-infobulle"><span class="fc-titre-bulle" style="color:#8FE39B">Carotte dorée</span><span class="fc-cuisses"><img src="/pages/raretes/cuisse_pleine.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine.png" alt="" width="18" height="18"> <span class="fc-gris">faim</span></span><span class="fc-cuisses"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"><img src="/pages/raretes/cuisse_pleine_or.png" alt="" width="18" height="18"> <span class="fc-gris">saturation</span></span><span class="fc-vide"></span><span class="fc-gris">Nourriture · <span style="color:#8FE39B">Exquis</span></span></div></figure>
</div>

De haut en bas : le nom à la couleur de la rareté, les enchantements, puis les statistiques de l'objet. La dernière ligne donne le type et la rareté. Pour les objets Inutiles et Communs, seule la couleur du nom indique la rareté : la dernière ligne ne donne que le type.

Les aliments montrent ce qu'ils rendent : une première ligne de cuisses pour la **faim**, une seconde, dorée, pour la **saturation**. Une cuisse vaut deux points, comme dans la barre de faim du jeu.
