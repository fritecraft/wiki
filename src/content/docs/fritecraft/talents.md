---
title: "Les Talents"
description: "Les 19 talents de Fritecraft : combat, récolte et artisanat. Comment ils progressent, leurs compétences et leurs commandes."
---

<!-- Page écrite à la main. Icônes dans public/pages/talents/ (dossier que les générateurs n'effacent pas). Styles : « Page Divinités » et « Pages à fiches » dans src/styles/fritecraft.css. -->

Les talents récompensent ce que vous faites déjà en jeu. Miner, couper du bois, se battre à l'épée, pêcher, réparer son équipement : chaque action fait gagner de l'expérience dans le talent correspondant. En montant de niveau, vous débloquez des compétences qui rendent ces activités plus efficaces : récoltes doublées, dégâts bonus, trésors cachés…

Il n'y a rien à choisir ni à activer : tous les talents progressent en même temps, au fil de votre façon de jouer. Le total de vos niveaux, le **niveau de puissance**, compte pour monter dans les [rangs](/rangs/presentation/), et les [adorations](/fritecraft/adorations/) peuvent accélérer certains talents.

<nav class="fc-cartes" aria-label="Les talents">
<a href="#épées" style="--fc-c:#b02e26"><img src="/pages/talents/iron_sword.png" alt="" width="48" height="48" loading="lazy"><span><b>Épées</b><small>Le combat rapide et précis, à l’épée.</small></span></a>
<a href="#haches" style="--fc-c:#b02e26"><img src="/pages/talents/iron_axe.png" alt="" width="48" height="48" loading="lazy"><span><b>Haches</b><small>Le combat brutal, à la hache.</small></span></a>
<a href="#masses" style="--fc-c:#b02e26"><img src="/pages/talents/mace.png" alt="" width="48" height="48" loading="lazy"><span><b>Masses</b><small>Écraser ses ennemis, à la masse.</small></span></a>
<a href="#lances" style="--fc-c:#b02e26"><img src="/pages/talents/iron_spear.png" alt="" width="48" height="48" loading="lazy"><span><b>Lances</b><small>Garder ses distances et empaler, à la lance.</small></span></a>
<a href="#tridents" style="--fc-c:#b02e26"><img src="/pages/talents/trident.png" alt="" width="48" height="48" loading="lazy"><span><b>Tridents</b><small>Le combat au trident, sur terre comme sous l’eau.</small></span></a>
<a href="#mains-nues" style="--fc-c:#b02e26"><img src="/pages/talents/leather.png" alt="" width="48" height="48" loading="lazy"><span><b>Mains nues</b><small>Se battre sans arme, avec ses poings.</small></span></a>
<a href="#archerie" style="--fc-c:#b02e26"><img src="/pages/talents/bow.png" alt="" width="48" height="48" loading="lazy"><span><b>Archerie</b><small>Le tir à l’arc.</small></span></a>
<a href="#arbalètes" style="--fc-c:#b02e26"><img src="/pages/talents/crossbow.png" alt="" width="48" height="48" loading="lazy"><span><b>Arbalètes</b><small>Le tir à l’arbalète.</small></span></a>
<a href="#apprivoisement" style="--fc-c:#b02e26"><img src="/pages/talents/bone.png" alt="" width="48" height="48" loading="lazy"><span><b>Apprivoisement</b><small>Se battre aux côtés de ses loups.</small></span></a>
<a href="#acrobaties" style="--fc-c:#b02e26"><img src="/pages/talents/feather.png" alt="" width="48" height="48" loading="lazy"><span><b>Acrobaties</b><small>Tomber sans se faire mal, esquiver les coups.</small></span></a>
<a href="#minage" style="--fc-c:#5e9e2b"><img src="/pages/talents/iron_pickaxe.png" alt="" width="48" height="48" loading="lazy"><span><b>Minage</b><small>Creuser la pierre et les minerais, à la pioche.</small></span></a>
<a href="#excavation" style="--fc-c:#5e9e2b"><img src="/pages/talents/iron_shovel.png" alt="" width="48" height="48" loading="lazy"><span><b>Excavation</b><small>Fouiller la terre, à la pelle, à la recherche de trésors.</small></span></a>
<a href="#herboristerie" style="--fc-c:#5e9e2b"><img src="/pages/talents/iron_hoe.png" alt="" width="48" height="48" loading="lazy"><span><b>Herboristerie</b><small>Cultiver et cueillir les plantes.</small></span></a>
<a href="#bûcheronnage" style="--fc-c:#5e9e2b"><img src="/pages/talents/oak_log.png" alt="" width="48" height="48" loading="lazy"><span><b>Bûcheronnage</b><small>Abattre les arbres.</small></span></a>
<a href="#pêche" style="--fc-c:#5e9e2b"><img src="/pages/talents/fishing_rod.png" alt="" width="48" height="48" loading="lazy"><span><b>Pêche</b><small>Pêcher des poissons… et bien plus.</small></span></a>
<a href="#alchimie" style="--fc-c:#3ab3da"><img src="/pages/talents/brewing_stand.png" alt="" width="48" height="48" loading="lazy"><span><b>Alchimie</b><small>Préparer des potions.</small></span></a>
<a href="#réparation" style="--fc-c:#3ab3da"><img src="/pages/talents/iron_block.png" alt="" width="48" height="48" loading="lazy"><span><b>Réparation</b><small>Réparer outils, armes et armures.</small></span></a>
<a href="#recyclage" style="--fc-c:#3ab3da"><img src="/pages/talents/gold_block.png" alt="" width="48" height="48" loading="lazy"><span><b>Recyclage</b><small>Récupérer les matériaux des objets usés.</small></span></a>
<a href="#fonderie" style="--fc-c:#3ab3da"><img src="/pages/talents/furnace.png" alt="" width="48" height="48" loading="lazy"><span><b>Fonderie</b><small>Mieux cuire les minerais.</small></span></a>
</nav>

<p class="fc-legende"><span style="--fc-c:#b02e26">Combat</span><span style="--fc-c:#5e9e2b">Récolte</span><span style="--fc-c:#3ab3da">Artisanat</span></p>

## Compétences actives

Sept talents ont une compétence active, plus puissante que les autres mais limitée dans le temps. Pour la déclencher :

1. Prenez l'outil du talent en main et faites un **clic droit** : un message indique que vous « préparez » l'outil.
2. Dans les secondes qui suivent, **frappez une créature ou cassez un bloc** : la compétence s'active.
3. Elle dure quelques secondes (de plus en plus longtemps avec le niveau), puis se recharge pendant **4 minutes**.

- <img class="shop-ico" src="/pages/talents/iron_sword.png" alt="Épée" title="Épée" width="32" height="32" loading="lazy"> **Attaque déchirante** ([Épées](#épées), épée en main) : frappe tout ce qui vous entoure et fait saigner les ennemis.
- <img class="shop-ico" src="/pages/talents/iron_axe.png" alt="Hache" title="Hache" width="32" height="32" loading="lazy"> **Tranche-crâne** ([Haches](#haches), hache en main) : chaque coup touche aussi les ennemis proches de la cible.
- **Berserk** ([Mains nues](#mains-nues), main vide) : 50 % de dégâts en plus, et les blocs tendres (terre, sable…) se cassent d'un coup de poing.
- <img class="shop-ico" src="/pages/talents/iron_pickaxe.png" alt="Pioche" title="Pioche" width="32" height="32" loading="lazy"> **Broyeur** ([Minage](#minage), pioche en main) : vous minez beaucoup plus vite, avec une chance de récolte triple.
- <img class="shop-ico" src="/pages/talents/iron_shovel.png" alt="Pelle" title="Pelle" width="32" height="32" loading="lazy"> **Foreur** ([Excavation](#excavation), pelle en main) : vous creusez plus vite, avec des trésors et de l'expérience triplés.
- <img class="shop-ico" src="/pages/talents/iron_hoe.png" alt="Houe" title="Houe" width="32" height="32" loading="lazy"> **Terre verte** ([Herboristerie](#herboristerie), houe en main) : fait pousser et propager les plantes, avec une chance de récolte triple.
- <img class="shop-ico" src="/pages/talents/iron_axe.png" alt="Hache" title="Hache" width="32" height="32" loading="lazy"> **Abatteur** ([Bûcheronnage](#bûcheronnage), hache en main) : abat l'arbre entier d'un seul coup.

La commande <code>/mcability</code> désactive la préparation au clic droit, pratique pour ne pas déclencher une compétence par erreur. <code>/mccooldown</code> affiche les recharges en cours.

## Combat

Huit talents pour se battre, chacun avec son arme, et deux pour survivre : tomber sans se blesser, et se faire aider de ses loups.

### Épées

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_sword.png" alt="Épée en fer" title="Épée en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le combat rapide et précis, à l’épée.</p>
<dl>
<div><dt>Progresser</dt><dd>Infliger des dégâts avec une épée.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Attaque déchirante</a></dd></div>
<div><dt>Commande</dt><dd><code>/swords</code></dd></div>
</dl>
</div>
</div>

- **Poignarder** : ajoute des dégâts à vos coups.
- **Hémorragie** : fait saigner la cible, qui perd de la vie pendant quelques secondes.
- **Contre-attaque** : renvoie une partie des dégâts reçus à l'attaquant.

### Haches

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_axe.png" alt="Hache en fer" title="Hache en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le combat brutal, à la hache.</p>
<dl>
<div><dt>Progresser</dt><dd>Frapper des créatures avec une hache.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Tranche-crâne</a></dd></div>
<div><dt>Commande</dt><dd><code>/axes</code></dd></div>
</dl>
</div>
</div>

- **Maîtrise des haches** : ajoute des dégâts à vos coups.
- **Coup critique** : une chance de doubler les dégâts.
- **Impact** : abîme fortement l'armure de la cible.
- **Impact puissant** : dégâts bonus et recul contre les ennemis sans armure.

### Masses

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/mace.png" alt="Masse" title="Masse" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Écraser ses ennemis, à la masse.</p>
<dl>
<div><dt>Progresser</dt><dd>Frapper des créatures avec une masse.</dd></div>
<div><dt>Commande</dt><dd><code>/maces</code></dd></div>
</dl>
</div>
</div>

- **Écrasement** : ajoute des dégâts à vos coups.
- **Estropier** : une chance de ralentir fortement la cible.

### Lances

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_spear.png" alt="Lance en fer" title="Lance en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Garder ses distances et empaler, à la lance.</p>
<dl>
<div><dt>Progresser</dt><dd>Frapper des créatures avec une lance.</dd></div>
<div><dt>Commande</dt><dd><code>/spears</code></dd></div>
</dl>
</div>
</div>

- **Maîtrise de la lance** : ajoute des dégâts à vos coups.
- **Élan** : une chance de gagner de la vitesse pendant quelques secondes en attaquant.

### Tridents

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/trident.png" alt="Trident" title="Trident" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le combat au trident, sur terre comme sous l’eau.</p>
<dl>
<div><dt>Progresser</dt><dd>Frapper des créatures avec un trident.</dd></div>
<div><dt>Commande</dt><dd><code>/tridents</code></dd></div>
</dl>
</div>
</div>

- **Empalement** : ajoute des dégâts aux coups de trident.

### Mains nues

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/leather.png" alt="Cuir" title="Cuir" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Se battre sans arme, avec ses poings.</p>
<dl>
<div><dt>Progresser</dt><dd>Infliger des dégâts à mains nues.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Berserk</a></dd></div>
<div><dt>Commande</dt><dd><code>/unarmed</code></dd></div>
</dl>
</div>
</div>

- **Bras d'acier** : vos poings frappent plus fort à mesure que vous progressez.
- **Déviation de flèches** : une chance de dévier les flèches qui vous visent.
- **Casse-blocs** : permet de casser certains blocs de pierre à mains nues.

### Archerie

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/bow.png" alt="Arc" title="Arc" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le tir à l’arc.</p>
<dl>
<div><dt>Progresser</dt><dd>Toucher des créatures avec des flèches tirées à l’arc.</dd></div>
<div><dt>Commande</dt><dd><code>/archery</code></dd></div>
</dl>
</div>
</div>

- **Tir précis** : ajoute des dégâts à vos flèches.
- **Récupération de flèches** : une chance de retrouver vos flèches sur le corps de vos victimes.

### Arbalètes

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/crossbow.png" alt="Arbalète" title="Arbalète" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Le tir à l’arbalète.</p>
<dl>
<div><dt>Progresser</dt><dd>Toucher des créatures avec une arbalète.</dd></div>
<div><dt>Commande</dt><dd><code>/crossbows</code></dd></div>
</dl>
</div>
</div>

- **Tir puissant** : ajoute des dégâts à vos carreaux.
- **Tir en ricochet** : vos flèches rebondissent sur les surfaces quand elles les touchent en biais.

### Apprivoisement

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/bone.png" alt="Os" title="Os" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Se battre aux côtés de ses loups.</p>
<dl>
<div><dt>Progresser</dt><dd>Apprivoiser des animaux (loups, chats…) et combattre avec ses loups.</dd></div>
<div><dt>Commande</dt><dd><code>/taming</code></dd></div>
</dl>
</div>
</div>

- **Connaissance des bêtes** : frappez un animal apprivoisé avec un os pour voir sa santé et son maître.
- **Appel de la nature** : accroupi, clic gauche avec 10 os (loup), 10 morues crues (ocelot) ou 10 pommes (cheval) pour invoquer un compagnon pendant 4 minutes.
- **Griffes acérées, Morsure** : vos loups font plus de dégâts et peuvent faire saigner.
- **Fourrure épaisse, Résistance aux chocs, Attentif à l'environnement** : vos loups résistent mieux au feu, aux explosions, aux chutes, aux cactus et à la lave.
- **Fast food** : vos loups se soignent en attaquant.
- **Super chien de chasse** : la magie et le poison soignent vos loups au lieu de les blesser.

### Acrobaties

<div class="fc-fiche" style="--fc-c:#b02e26">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/feather.png" alt="Plume" title="Plume" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Tomber sans se faire mal, esquiver les coups.</p>
<dl>
<div><dt>Progresser</dt><dd>Subir des dégâts de chute (sans mourir) et esquiver en combat.</dd></div>
<div><dt>Commande</dt><dd><code>/acrobatics</code></dd></div>
</dl>
</div>
</div>

- **Roulade** : une chance de réduire ou d'annuler les dégâts de chute ; accroupi pendant la chute, la roulade gracieuse est deux fois plus efficace.
- **Esquive** : une chance de diviser par deux les dégâts reçus en combat.

## Récolte

Les talents des ressources : plus de minerais, de bois, de récoltes et de trésors.

### Minage

<div class="fc-fiche" style="--fc-c:#5e9e2b">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_pickaxe.png" alt="Pioche en fer" title="Pioche en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Creuser la pierre et les minerais, à la pioche.</p>
<dl>
<div><dt>Progresser</dt><dd>Miner de la pierre et des minerais avec une pioche.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Broyeur</a></dd></div>
<div><dt>Commande</dt><dd><code>/mining</code></dd></div>
</dl>
</div>
</div>

- **Double récolte** : une chance d'obtenir deux fois plus de ressources.
- **Filon-mère** : aux plus hauts niveaux, une chance de récolte triple.
- **Minage explosif** : visez une TNT avec la pioche et faites un clic droit pour la faire exploser à distance : plus de minerais, moins de débris (recharge : 1 minute).
- **Grosses explosions** : votre TNT explose plus largement.
- **Expert en démolition** : vous subissez moins de dégâts de vos propres explosions.

### Excavation

<div class="fc-fiche" style="--fc-c:#5e9e2b">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_shovel.png" alt="Pelle en fer" title="Pelle en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Fouiller la terre, à la pelle, à la recherche de trésors.</p>
<dl>
<div><dt>Progresser</dt><dd>Creuser terre, sable, gravier, argile, neige… avec une pelle.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Foreur</a></dd></div>
<div><dt>Commande</dt><dd><code>/excavation</code></dd></div>
</dl>
</div>
</div>

- **Archéologie** : une chance de déterrer des trésors, et de l'expérience en bonus.

### Herboristerie

<div class="fc-fiche" style="--fc-c:#5e9e2b">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_hoe.png" alt="Houe en fer" title="Houe en fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Cultiver et cueillir les plantes.</p>
<dl>
<div><dt>Progresser</dt><dd>Récolter des cultures, des fleurs et des plantes. La houe sert à activer la compétence ; les récoltes se font aussi à la main.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Terre verte</a></dd></div>
<div><dt>Commande</dt><dd><code>/herbalism</code></dd></div>
</dl>
</div>
</div>

- **Double récolte** : une chance de récolter deux fois plus.
- **Abondance verdoyante** : aux plus hauts niveaux, une chance de récolte triple.
- **Main verte** : replante automatiquement les cultures que vous récoltez.
- **Doigts à champignons** : propage le mycélium sur la terre et l'herbe.
- **Régime du fermier** : les aliments des cultures nourrissent davantage.
- **Chance d'Hylian** : couper de l'herbe ou des fleurs donne parfois des objets rares.

### Bûcheronnage

<div class="fc-fiche" style="--fc-c:#5e9e2b">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/oak_log.png" alt="Bûche de chêne" title="Bûche de chêne" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Abattre les arbres.</p>
<dl>
<div><dt>Progresser</dt><dd>Couper des bûches.</dd></div>
<div><dt>Compétence active</dt><dd><a href="#compétences-actives">Abatteur</a></dd></div>
<div><dt>Commande</dt><dd><code>/woodcutting</code></dd></div>
</dl>
</div>
</div>

- **Double récolte** : une chance d'obtenir deux fois plus de bûches.
- **Coupe nette** : aux plus hauts niveaux, une chance de récolte triple.
- **Soufflage** : les feuilles se cassent instantanément.
- **Touchons du bois** : l'Abatteur fait parfois tomber des objets bonus.
- **Écorceur** : récupère des matériaux utiles en abattant les arbres.

### Pêche

<div class="fc-fiche" style="--fc-c:#5e9e2b">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/fishing_rod.png" alt="Canne à pêche" title="Canne à pêche" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Pêcher des poissons… et bien plus.</p>
<dl>
<div><dt>Progresser</dt><dd>Pêcher.</dd></div>
<div><dt>Commande</dt><dd><code>/fishing</code></dd></div>
</dl>
</div>
</div>

- **Chasseur de trésors** : remonte des objets inhabituels.
- **Pêche magique** : remonte parfois des objets enchantés.
- **Secousse** : accrochez un monstre avec la canne pour lui faire tomber un objet.
- **Maître pêcheur** : les poissons mordent plus vite, surtout depuis un bateau.
- **Pêche sur glace** : pêchez à travers la glace.
- **Régime du pêcheur** : le poisson nourrit davantage.

## Artisanat

Préparer, réparer, recycler et cuire. Recyclage et Fonderie sont des talents dérivés : leur niveau dépend de deux autres talents.

### Alchimie

<div class="fc-fiche" style="--fc-c:#3ab3da">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/brewing_stand.png" alt="Alambic" title="Alambic" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Préparer des potions.</p>
<dl>
<div><dt>Progresser</dt><dd>Préparer des potions à l’alambic.</dd></div>
<div><dt>Commande</dt><dd><code>/alchemy</code></dd></div>
</dl>
</div>
</div>

- **Catalyse** : vos potions se préparent plus vite.
- **Concoctions** : débloque de nouveaux ingrédients et de nouvelles potions.

### Réparation

<div class="fc-fiche" style="--fc-c:#3ab3da">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/iron_block.png" alt="Bloc de fer" title="Bloc de fer" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Réparer outils, armes et armures.</p>
<dl>
<div><dt>Progresser</dt><dd>Réparer des objets sur l’enclume de réparation : un bloc de fer posé au sol. Clic droit sur le bloc avec l’objet en main, le matériau dans l’inventaire (lingot de fer pour un objet en fer, etc.).</dd></div>
<div><dt>Commande</dt><dd><code>/repair</code></dd></div>
</dl>
</div>
</div>

- **Paliers de matériaux** : la pierre, puis le fer, l'or et le diamant se débloquent avec le niveau.
- **Maîtrise de la forge** : chaque réparation rend plus de solidité.
- **Superbe réparation** : une chance de réparer deux fois plus.
- **Forge arcanique** : une chance de garder les enchantements de l'objet réparé.

### Recyclage

<div class="fc-fiche" style="--fc-c:#3ab3da">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/gold_block.png" alt="Bloc d’or" title="Bloc d’or" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Récupérer les matériaux des objets usés.</p>
<dl>
<div><dt>Progresser</dt><dd>Talent dérivé : il ne se monte pas directement.</dd></div>
<div><dt>Niveau</dt><dd>La moyenne de <a href="#réparation">Réparation</a> et de <a href="#pêche">Pêche</a></dd></div>
<div><dt>Commande</dt><dd><code>/salvage</code></dd></div>
</dl>
</div>
</div>

- **Recyclage** : clic droit avec un outil, une arme ou une armure sur un bloc d'or posé au sol pour récupérer une partie de ses matériaux.
- **Collecte de fragments** : plus le niveau est haut, plus vous récupérez de matériaux.
- **Recyclage arcanique** : une chance d'extraire les enchantements de l'objet dans des livres.

### Fonderie

<div class="fc-fiche" style="--fc-c:#3ab3da">
<div class="fc-fiche-icones"><img class="fc-bougie" src="/pages/talents/furnace.png" alt="Fourneau" title="Fourneau" width="64" height="64" loading="lazy"></div>
<div class="fc-fiche-texte">
<p class="fc-epithete">Mieux cuire les minerais.</p>
<dl>
<div><dt>Progresser</dt><dd>Talent dérivé : il ne se monte pas directement.</dd></div>
<div><dt>Niveau</dt><dd>La moyenne de <a href="#minage">Minage</a> et de <a href="#réparation">Réparation</a></dd></div>
<div><dt>Commande</dt><dd><code>/smelting</code></dd></div>
</dl>
</div>
</div>

- **Seconde cuisson** : une chance de doubler le résultat d'une cuisson.
- **Efficacité du combustible** : le combustible brûle plus longtemps dans les fours.
- **Minage en flux** : une chance que les minerais sortent déjà cuits quand vous les minez.

## Commandes

| Commande | Effet |
| --- | --- |
| <code>/mcstats</code> | Vos niveaux et votre expérience dans chaque talent (aussi <code>/stats</code>). |
| <code>/&lt;talent&gt;</code> | Le détail d'un talent : vos compétences, leurs chances et ce qui reste à débloquer. Le nom est en anglais : <code>/mining</code>, <code>/swords</code>… (voir chaque fiche). |
| <code>/mmopower</code> | Votre niveau de puissance : le total de vos niveaux. |
| <code>/mctop [talent]</code> | Le classement des joueurs, général ou pour un talent. |
| <code>/mcrank [joueur]</code> | Votre place (ou celle d'un joueur) dans les classements. |
| <code>/inspect &lt;joueur&gt;</code> | Les niveaux d'un autre joueur. |
| <code>/mccooldown</code> | Le temps de recharge restant de vos compétences actives. |
| <code>/mcability</code> | Active ou désactive la préparation des compétences actives au clic droit. |
| <code>/mcscoreboard</code> | Affiche ou masque le tableau des talents sur le côté de l'écran. |
| <code>/mcnotify</code> | Active ou désactive les messages des compétences dans le tchat. |

### Groupes

En groupe, vous pouvez parler entre vous et vous rejoindre facilement pendant une exploration.

| Commande | Effet |
| --- | --- |
| <code>/party create &lt;nom&gt;</code> | Crée un groupe. |
| <code>/party invite &lt;joueur&gt;</code> | Invite un joueur dans votre groupe. |
| <code>/party accept</code> | Accepte une invitation. |
| <code>/party quit</code> | Quitte le groupe. |
| <code>/p [message]</code> | Parle dans le tchat du groupe ; sans message, bascule entre le tchat du groupe et le tchat général. |
| <code>/ptp &lt;joueur&gt;</code> | Se téléporte à un membre du groupe. |
