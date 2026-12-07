#!/usr/bin/env python3
"""Génère la section « Talents » du wiki : une présentation, une page par talent (17) et une page d'XP au combat.

Usage :  python3 generators/gen_talents.py            (config mcMMO du serveur Test)
         MCMMO_DIR=/chemin/vers/plugins/mcMMO python3 generators/gen_talents.py

Sources (config mcMMO du serveur, jamais copiée dans le dépôt) : experience.yml (XP par action, formule de niveau),
skillranks.yml (niveaux de déblocage), advanced.yml (chances et dégâts), potions.yml (ingrédients), treasures.yml et
fishing_treasures.yml (trésors) ; favoris des divinités : code/adorations/adorations.yml ; noms français des blocs et
des créatures : fichier de langue du jeu (voir gen_adorations.py). Les textes éditoriaux (épithètes, descriptions des
compétences) sont écrits dans ce fichier. Les pages générées sont commitées ; ne PAS les éditer à la main.

Règles : wiki pour les joueurs, aucun détail d'infrastructure ; les valeurs publiées sont celles du serveur (mode
standard, niveaux 1 à 100). Les formules reprennent le code de mcMMO 2.3 (vérifié le 06/12/2026).
"""
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'generators'))
import gen_adorations as ga  # noqa: E402  (noms français et icônes déjà téléchargées)

MCMMO = Path(os.environ.get('MCMMO_DIR', ROOT.parent / 'fritecraft_2027/servers/test/data/plugins/mcMMO'))
ADORATIONS = ROOT.parent / 'code/adorations/adorations.yml'
OUT = ROOT / 'src/content/docs/talents'
LV = (10, 25, 50, 75, 100)          # niveaux affichés dans les tableaux de progression
COULEUR = {'combat': '#b02e26', 'recolte': '#5e9e2b', 'artisanat': '#3ab3da'}
CAT_NOM = {'combat': 'Combat', 'recolte': 'Récolte', 'artisanat': 'Artisanat'}


def yml(nom):
    return yaml.safe_load((MCMMO / nom).read_text(encoding='utf-8'))


EXP = yml('experience.yml')
RANKS = yml('skillranks.yml')
ADV = yml('advanced.yml')['Skills']
POTIONS = yml('potions.yml')
TREASURES = yml('treasures.yml')
FISHING = yml('fishing_treasures.yml')
L = ga.lang()
fmt = ga.fmt


# ---------------------------------------------------------------- outils numériques
def mult_xp(cle):
    f = EXP['Experience_Formula']
    return float(f['Multiplier']['Global']) * float(f['Skill_Multiplier'].get(cle, 1.0))


def xp_niveau(n):
    """XP pour passer du niveau n au niveau n+1 (mode standard : somme de 10 niveaux du mode classique)."""
    f = EXP['Experience_Formula']['Linear_Values']
    base, m = f['base'], f['multiplier']
    return 10 * base + m * (100 * n + 55)


def niveaux(skill, sub):
    """Niveaux de déblocage (un par rang) ; [1] si la compétence n'est pas dans skillranks.yml."""
    try:
        r = RANKS[skill][sub]['Standard']
        return [max(1, int(v)) for _, v in sorted(r.items(), key=lambda kv: int(kv[0].split('_')[1]))]
    except KeyError:
        return [1]


def chance(niv, cmax, mbl):
    return cmax * min(niv, mbl) / mbl


def fr(n):
    """Entier avec espace insécable fine comme séparateur de milliers."""
    return f'{int(n):,}'.replace(',', '\u202f')


def pct(x):
    return fmt(x) + ' %'


def tableau(entetes, lignes, droite=()):
    ali = ['---:' if i in droite else '---' for i in range(len(entetes))]
    out = ['| ' + ' | '.join(entetes) + ' |', '| ' + ' | '.join(ali) + ' |']
    for lg in lignes:
        out.append('| ' + ' | '.join(str(c) for c in lg) + ' |')
    return '\n'.join(out)


def tab_chances(lignes):
    """lignes : (nom, chance max, niveau pour le max, niveau de déblocage, [valeur à afficher selon le niveau])."""
    rows = []
    for nom, cmax, mbl, deb in lignes:
        rows.append([nom] + [pct(chance(n, cmax, mbl)) if n >= deb else '—' for n in LV])
    return tableau(['Compétence'] + [f'Niv. {n}' for n in LV], rows, droite=range(1, 6))


def tab_rangs(entetes, niv, colonnes):
    """Une ligne par rang : rang, niveau de déblocage, puis chaque colonne (liste de valeurs par rang)."""
    rows = []
    for i, n in enumerate(niv):
        rows.append([i + 1, n] + [c[i] if i < len(c) else '—' for c in colonnes])
    return tableau(['Rang', 'Niveau'] + entetes, rows, droite=range(0, 2 + len(colonnes)))


def duree_ability(nom, deb):
    cap = ADV['General']['Ability']['Length']['Standard']
    pas, plafond = cap['IncreaseLevel'], cap['CapLevel']
    niv = [n for n in (deb, 10, 25, 50, 75, 100) if n >= deb]
    niv = sorted(set(niv))
    rows = [[n, f"{2 + min(plafond, n) // pas} s"] for n in niv]
    return (f"**{nom}** dure 2 secondes, plus 1 seconde tous les {pas} niveaux (jusqu'au niveau {plafond}), "
            f"et se recharge ensuite pendant 4 minutes.\n\n" + tableau(['Niveau', 'Durée'], rows, droite=(0, 1)))


# ---------------------------------------------------------------- noms
SPECIAL_MOB = {'pig_zombie': 'zombified_piglin', 'mushroom_cow': 'mooshroom', 'snowman': 'snow_golem'}


def nom_bloc(cle):
    k = cle.lower()
    for p in ('block', 'item'):
        if f'{p}.minecraft.{k}' in L:
            return L[f'{p}.minecraft.{k}']
    return cle.replace('_', ' ').capitalize()


def nom_mob(cle):
    k = SPECIAL_MOB.get(cle.lower(), cle.lower())
    return L.get(f'entity.minecraft.{k}', cle.replace('_', ' ').capitalize())


def icone_locale(ident):
    """Icône déjà présente dans public/boutiques/icones (aucun téléchargement)."""
    i = ga.ICON_ALIAS.get(ident, ident)
    return f'/boutiques/icones/{i}.png' if (ga.ICONES / f'{i}.png').exists() else None


def tab_xp_blocs(cle_exp, colonne='Bloc', mult_cle=None):
    vals = EXP['Experience_Values'][cle_exp]
    m = mult_xp(mult_cle or cle_exp)
    lignes = []
    for k, v in vals.items():
        if not isinstance(v, (int, float)) or v <= 0:
            continue
        lignes.append((nom_bloc(k), v * m, icone_locale(k.lower())))
    lignes.sort(key=lambda t: (-t[1], ga.tri_cle(t[0])))
    out = [f'| {colonne} | XP |', '| --- | ---: |']
    for n, xp, ic in lignes:
        img = f'<img class="shop-ico" src="{ic}" alt="" width="32" height="32" loading="lazy"> ' if ic else ''
        out.append(f'| {img}{n} | {fmt(xp)} |')
    return '\n'.join(out)


# ---------------------------------------------------------------- favoris des divinités
SLUG_CLE = {'swords': 'epees', 'axes': 'haches', 'maces': 'masses', 'spears': 'lances', 'tridents': 'tridents',
            'archery': 'archerie', 'crossbows': 'arbaletes', 'acrobatics': 'acrobaties', 'mining': 'minage',
            'excavation': 'excavation', 'herbalism': 'herboristerie', 'woodcutting': 'bucheronnage',
            'fishing': 'peche', 'alchemy': 'alchimie', 'repair': 'reparation', 'salvage': 'recyclage',
            'smelting': 'fonderie'}


def favoris():
    d = yaml.safe_load(ADORATIONS.read_text(encoding='utf-8'))['divinities']
    res = {}
    for _, v in d.items():
        nom = v['meta']['fullname']
        for f in v.get('favorites') or []:
            res.setdefault(SLUG_CLE[f], []).append(nom)
    return res


FAV = favoris()


# ---------------------------------------------------------------- données éditoriales
def T(slug, cat, nom, cle, icone, epi, prog, cmd, ordre, skills, active=None, derive=None, intro=None):
    return dict(slug=slug, cat=cat, nom=nom, cle=cle, icone=icone, epi=epi, prog=prog, cmd=cmd, ordre=ordre,
                skills=skills, active=active, derive=derive, intro=intro)


SPECS = [
    T('epees', 'combat', 'Épées', 'Swords', 'iron_sword.png', 'Le combat rapide et précis, à l’épée.',
      'Infliger des dégâts avec une épée.', '/swords', 1,
      [('Poignarder', 'Ajoute des dégâts à vos coups.', 'Stab'),
       ('Hémorragie', 'Fait saigner la cible, qui perd de la vie pendant quelques secondes.', 'Rupture'),
       ('Contre-attaque', "Renvoie une partie des dégâts reçus à l'attaquant.", 'CounterAttack'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'SwordsLimitBreak')],
      active=('Attaque déchirante', 'SerratedStrikes', "frappe tout ce qui vous entoure et fait saigner les ennemis")),
    T('haches', 'combat', 'Haches', 'Axes', 'iron_axe.png', 'Le combat brutal, à la hache.',
      'Frapper des créatures avec une hache.', '/axes', 2,
      [('Maîtrise des haches', 'Ajoute des dégâts à vos coups.', 'AxeMastery'),
       ('Coup critique', 'Une chance de doubler les dégâts.', 'CriticalStrikes'),
       ('Impact', "Abîme fortement l'armure de la cible.", 'ArmorImpact'),
       ('Impact puissant', 'Dégâts bonus et recul contre les ennemis sans armure.', 'GreaterImpact'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'AxesLimitBreak')],
      active=('Tranche-crâne', 'SkullSplitter', 'chaque coup touche aussi les ennemis proches de la cible')),
    T('masses', 'combat', 'Masses', 'Maces', 'mace.png', 'Écraser ses ennemis, à la masse.',
      'Frapper des créatures avec une masse.', '/maces', 3,
      [('Écrasement', 'Ajoute des dégâts à vos coups.', 'Crush'),
       ('Estropier', 'Une chance de ralentir fortement la cible.', 'Cripple'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'MacesLimitBreak')]),
    T('lances', 'combat', 'Lances', 'Spears', 'iron_spear.png', 'Garder ses distances et empaler, à la lance.',
      'Frapper des créatures avec une lance.', '/spears', 4,
      [('Maîtrise de la lance', 'Ajoute des dégâts à vos coups.', 'SpearMastery'),
       ('Élan', 'Une chance de gagner de la vitesse pendant quelques secondes en attaquant.', 'Momentum'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'SpearsLimitBreak')]),
    T('tridents', 'combat', 'Tridents', 'Tridents', 'trident.png', 'Le combat au trident, sur terre comme sous l’eau.',
      'Frapper des créatures avec un trident.', '/tridents', 5,
      [('Empalement', 'Ajoute des dégâts aux coups de trident.', 'Impale'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'TridentsLimitBreak')]),
    T('archerie', 'combat', 'Archerie', 'Archery', 'bow.png', 'Le tir à l’arc.',
      'Toucher des créatures avec des flèches tirées à l’arc.', '/archery', 6,
      [('Tir précis', 'Ajoute des dégâts à vos flèches.', 'SkillShot'),
       ('Récupération de flèches', 'Une chance de retrouver vos flèches sur le corps de vos victimes.', 'ArrowRetrieval'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'ArcheryLimitBreak')]),
    T('arbaletes', 'combat', 'Arbalètes', 'Crossbows', 'crossbow.png', 'Le tir à l’arbalète.',
      'Toucher des créatures avec une arbalète.', '/crossbows', 7,
      [('Tir puissant', 'Ajoute des dégâts à vos carreaux.', 'PoweredShot'),
       ('Tir en ricochet', 'Vos flèches rebondissent sur les surfaces quand elles les touchent en biais.', 'TrickShot'),
       ('Dépassement des limites', 'Dégâts supplémentaires contre les joueurs.', 'CrossbowsLimitBreak')]),
    T('acrobaties', 'combat', 'Acrobaties', 'Acrobatics', 'feather.png',
      'Tomber sans se faire mal, esquiver les coups.',
      'Subir des dégâts de chute (sans mourir) et esquiver en combat.', '/acrobatics', 8,
      [('Roulade', "Une chance de réduire ou d'annuler les dégâts de chute ; accroupi pendant la chute, la roulade "
                   'gracieuse est deux fois plus efficace.', 'Roll'),
       ('Esquive', 'Une chance de diviser par deux les dégâts reçus en combat.', 'Dodge')]),
    T('minage', 'recolte', 'Minage', 'Mining', 'iron_pickaxe.png', 'Creuser la pierre et les minerais, à la pioche.',
      'Miner de la pierre et des minerais avec une pioche.', '/mining', 1,
      [('Double récolte', "Une chance d'obtenir deux fois plus de ressources.", 'DoubleDrops'),
       ('Filon-mère', 'Aux plus hauts niveaux, une chance de récolte triple.', 'MotherLode'),
       ('Minage explosif', 'Visez une TNT avec la pioche et faites un clic droit pour la faire exploser à distance : '
                           'plus de minerais, moins de débris (recharge : 1 minute).', 'BlastMining'),
       ('Grosses explosions', 'Votre TNT explose plus largement.', 'BiggerBombs'),
       ('Expert en démolition', 'Vous subissez moins de dégâts de vos propres explosions.', 'DemolitionsExpertise')],
      active=('Broyeur', 'SuperBreaker', 'vous minez beaucoup plus vite, avec une chance de récolte triple')),
    T('excavation', 'recolte', 'Excavation', 'Excavation', 'iron_shovel.png',
      'Fouiller la terre, à la pelle, à la recherche de trésors.',
      'Creuser terre, sable, gravier, argile, neige… avec une pelle.', '/excavation', 2,
      [('Archéologie', "Une chance de déterrer des trésors, et de l'expérience en bonus.", 'Archaeology')],
      active=('Foreur', 'GigaDrillBreaker', 'vous creusez plus vite, avec des trésors et de l’expérience triplés')),
    T('herboristerie', 'recolte', 'Herboristerie', 'Herbalism', 'iron_hoe.png', 'Cultiver et cueillir les plantes.',
      'Récolter des cultures, des fleurs et des plantes. La houe sert à activer la compétence ; les récoltes se font '
      'aussi à la main.', '/herbalism', 3,
      [('Double récolte', 'Une chance de récolter deux fois plus.', 'DoubleDrops'),
       ('Abondance verdoyante', 'Aux plus hauts niveaux, une chance de récolte triple.', 'VerdantBounty'),
       ('Main verte', 'Replante automatiquement les cultures que vous récoltez.', 'GreenThumb'),
       ('Doigts à champignons', 'Propage le mycélium sur la terre et l’herbe.', 'ShroomThumb'),
       ('Régime du fermier', 'Les aliments des cultures nourrissent davantage.', 'FarmersDiet'),
       ("Chance d'Hylian", 'Couper de l’herbe ou des fleurs donne parfois des objets rares.', 'HylianLuck')],
      active=('Terre verte', 'GreenTerra', 'fait pousser et propager les plantes, avec une chance de récolte triple')),
    T('bucheronnage', 'recolte', 'Bûcheronnage', 'Woodcutting', 'oak_log.png', 'Abattre les arbres.',
      'Couper des bûches.', '/woodcutting', 4,
      [('Double récolte', "Une chance d'obtenir deux fois plus de bûches.", 'HarvestLumber'),
       ('Coupe nette', 'Aux plus hauts niveaux, une chance de récolte triple.', 'CleanCuts'),
       ('Soufflage', 'Les feuilles se cassent instantanément.', 'LeafBlower'),
       ('Touchons du bois', "L'Abatteur fait parfois tomber des objets bonus.", 'KnockOnWood')],
      active=('Abatteur', 'TreeFeller', "abat l'arbre entier d'un seul coup")),
    T('peche', 'recolte', 'Pêche', 'Fishing', 'fishing_rod.png', 'Pêcher des poissons… et bien plus.',
      'Pêcher.', '/fishing', 5,
      [('Chasseur de trésors', 'Remonte des objets inhabituels.', 'TreasureHunter'),
       ('Pêche magique', 'Remonte parfois des objets enchantés.', 'MagicHunter'),
       ('Secousse', 'Accrochez un monstre avec la canne pour lui faire tomber un objet.', 'Shake'),
       ('Maître pêcheur', 'Les poissons mordent plus vite, surtout depuis un bateau.', 'MasterAngler'),
       ('Pêche sur glace', 'Pêchez à travers la glace.', 'IceFishing'),
       ('Régime du pêcheur', 'Le poisson nourrit davantage.', 'FishermansDiet')]),
    T('alchimie', 'artisanat', 'Alchimie', 'Alchemy', 'brewing_stand.png', 'Préparer des potions.',
      'Préparer des potions à l’alambic.', '/alchemy', 1,
      [('Catalyse', 'Vos potions se préparent plus vite.', 'Catalysis'),
       ('Concoctions', 'Débloque de nouveaux ingrédients et de nouvelles potions.', 'Concoctions')]),
    T('reparation', 'artisanat', 'Réparation', 'Repair', 'iron_block.png', 'Réparer outils, armes et armures.',
      'Réparer des objets sur l’enclume de réparation : un bloc de fer posé au sol. Clic droit sur le bloc avec '
      'l’objet en main, le matériau dans l’inventaire (lingot de fer pour un objet en fer, etc.).', '/repair', 2,
      [('Maîtrise de la forge', 'Chaque réparation rend plus de solidité.', 'RepairMastery'),
       ('Superbe réparation', 'Une chance de réparer deux fois plus.', 'SuperRepair'),
       ('Forge arcanique', "Une chance de garder les enchantements de l'objet réparé.", 'ArcaneForging')]),
    T('recyclage', 'artisanat', 'Recyclage', 'Salvage', 'gold_block.png', 'Récupérer les matériaux des objets usés.',
      'Talent dérivé : il ne se monte pas directement.', '/salvage', 3,
      [('Collecte de fragments', 'Plus le niveau est haut, plus vous récupérez de matériaux d’un coup.', 'ScrapCollector'),
       ('Recyclage arcanique', "Une chance d'extraire les enchantements de l'objet dans des livres.", 'ArcaneSalvage')],
      derive=('Réparation', 'Pêche', 'reparation', 'peche')),
    T('fonderie', 'artisanat', 'Fonderie', 'Smelting', 'furnace.png', 'Mieux cuire les minerais.',
      'Talent dérivé : il ne se monte pas directement.', '/smelting', 4,
      [('Seconde cuisson', 'Une chance de doubler le résultat d’une cuisson.', 'SecondSmelt'),
       ('Efficacité du combustible', 'Le combustible brûle plus longtemps dans les fours.', 'FuelEfficiency'),
       ('Minage en flux', 'Une chance que les minerais sortent déjà cuits quand vous les minez.', 'FluxMining'),
       ('Comprendre l’art', 'L’expérience vanilla gagnée en cuisant est multipliée.', 'UnderstandingTheArt')],
      derive=('Minage', 'Réparation', 'minage', 'reparation')),
]
PAR_SLUG = {s['slug']: s for s in SPECS}


# ---------------------------------------------------------------- progression par talent
def prog_epees():
    S = ADV['Swords']
    st = S['Stab']
    rup = S['Rupture']['Rupture_Mechanics']
    cnt = S['CounterAttack']
    niv_st = niveaux('Swords', 'Stab')
    niv_ru = niveaux('Swords', 'Rupture')
    out = ['### Hémorragie',
           f"Chaque coup a une chance d'infliger une hémorragie de {rup['Duration_In_Seconds']['Against_Mobs']} secondes : "
           'la cible perd de la vie deux fois par seconde, sans tenir compte de l’armure, mais sans pouvoir en mourir.',
           tab_rangs(['Chance par coup', 'Dégâts par tic (monstres)', 'Dégâts par tic (joueurs)'], niv_ru,
                     [[f"{rup['Chance_To_Apply_On_Hit'][f'Rank_{i}']} %" for i in range(1, len(niv_ru) + 1)],
                      [fmt(rup['Tick_Interval_Damage']['Against_Mobs'][f'Rank_{i}']) for i in range(1, len(niv_ru) + 1)],
                      [fmt(rup['Tick_Interval_Damage']['Against_Players'][f'Rank_{i}']) for i in range(1, len(niv_ru) + 1)]]),
           '### Poignarder',
           'Dégâts ajoutés à chaque coup d’épée.',
           tab_rangs(['Dégâts bonus'], niv_st,
                     [[fmt(st['Base_Damage'] + (i + 1) * st['Per_Rank_Multiplier']) for i in range(len(niv_st))]]),
           '### Contre-attaque',
           f"Quand vous recevez un coup au corps à corps, vous avez une chance de renvoyer {fmt(100 / cnt['DamageModifier'])} % "
           'des dégâts à l’attaquant.',
           tab_chances([('Chance de contre-attaque', cnt['ChanceMax'], cnt['MaxBonusLevel']['Standard'],
                         niveaux('Swords', 'CounterAttack')[0])]),
           limites('Swords', 'SwordsLimitBreak')]
    return out


def limites(skill, sub):
    niv = niveaux(skill, sub)
    return ('### Dépassement des limites\n'
            f"Tous les {niv[1] - niv[0] if len(niv) > 1 else 10} niveaux, vos coups font un peu plus de dégâts "
            f'**contre les joueurs** ({len(niv)} paliers, de {niv[0]} à {niv[-1]}). Sans effet contre les créatures.')


def prog_haches():
    A = ADV['Axes']
    cs = A['CriticalStrikes']
    gi = A['GreaterImpact']
    niv_m = niveaux('Axes', 'AxeMastery')
    niv_a = niveaux('Axes', 'ArmorImpact')
    return ['### Maîtrise des haches', 'Dégâts ajoutés à chaque coup de hache.',
            tab_rangs(['Dégâts bonus'], niv_m, [[fmt((i + 1) * A['AxeMastery']['RankDamageMultiplier'])
                                                 for i in range(len(niv_m))]]),
            '### Coup critique',
            f"Un coup critique multiplie les dégâts par {fmt(cs['PVE_Modifier'])} contre les créatures "
            f"(par {fmt(cs['PVP_Modifier'])} contre les joueurs).",
            tab_chances([('Chance de coup critique', cs['ChanceMax'], cs['MaxBonusLevel']['Standard'],
                          niveaux('Axes', 'CriticalStrikes')[0])]),
            '### Impact puissant',
            f"À partir du niveau {niveaux('Axes', 'GreaterImpact')[0]}, chaque coup contre un ennemi **sans armure** a "
            f"{fmt(gi['Chance'])} % de chances d'infliger {fmt(gi['BonusDamage'])} dégâts de plus et de le repousser "
            f"{fmt(gi['KnockbackModifier'])} fois plus loin.",
            '### Impact',
            f"Chaque coup a {fmt(A['ArmorImpact']['Chance'])} % de chances d'abîmer l'armure de la cible ; l'usure "
            f"infligée augmente à chacun des {len(niv_a)} rangs (tous les 5 niveaux, de {niv_a[1]} à {niv_a[-1]}).",
            limites('Axes', 'AxesLimitBreak')]


def prog_masses():
    M = ADV['Maces']
    niv_c = niveaux('Maces', 'Crush')
    niv_k = niveaux('Maces', 'Cripple')
    return ['### Écrasement', 'Dégâts ajoutés à chaque coup de masse.',
            tab_rangs(['Dégâts bonus'], niv_c, [[fmt(M['Crush']['Base_Damage'] + (i + 1) * M['Crush']['Rank_Damage_Multiplier'])
                                                for i in range(len(niv_c))]]),
            '### Estropier', 'Chance de ralentir fortement la cible à chaque coup.',
            tab_rangs(['Chance par coup'], niv_k, [[f"{M['Cripple']['Chance_To_Apply_On_Hit'][f'Rank_{i}']} %"
                                                    for i in range(1, len(niv_k) + 1)]]),
            limites('Maces', 'MacesLimitBreak')]


def prog_lances():
    S = ADV['Spears']
    niv_m = niveaux('Spears', 'SpearMastery')
    niv_e = niveaux('Spears', 'Momentum')
    return ['### Maîtrise de la lance', 'Dégâts ajoutés à chaque coup de lance.',
            tab_rangs(['Dégâts bonus'], niv_m, [[fmt((i + 1) * S['SpearMastery']['Rank_Damage_Multiplier'])
                                                 for i in range(len(niv_m))]]),
            '### Élan', 'Chance de gagner de la vitesse pendant quelques secondes à chaque coup.',
            tab_rangs(['Chance par coup'], niv_e, [[f"{S['Momentum']['Chance_To_Apply_On_Hit'][f'Rank_{i}']} %"
                                                    for i in range(1, len(niv_e) + 1)]]),
            limites('Spears', 'SpearsLimitBreak')]


def prog_tridents():
    T_ = ADV['Tridents']['Impale']
    niv = niveaux('Tridents', 'Impale')
    return ['### Empalement', 'Dégâts ajoutés à chaque coup de trident.',
            tab_rangs(['Dégâts bonus'], niv, [[fmt(T_['Base_Damage'] + (i + 1) * T_['Rank_Damage_Multiplier'])
                                               for i in range(len(niv))]]),
            limites('Tridents', 'TridentsLimitBreak')]


def prog_archerie():
    A = ADV['Archery']
    sk = A['SkillShot']
    niv = niveaux('Archery', 'SkillShot')
    ar = A['ArrowRetrieval']
    return ['### Tir précis',
            f"Chaque rang ajoute {fmt(sk['RankDamageMultiplier'])} % de dégâts à vos flèches, sans dépasser "
            f"+{fmt(sk['MaxDamage'])} dégâts.",
            tab_rangs(['Dégâts bonus'], niv, [[f"+{fmt((i + 1) * sk['RankDamageMultiplier'])} %" for i in range(len(niv))]]),
            '### Récupération de flèches',
            tab_chances([('Chance de retrouver la flèche', ar['ChanceMax'], ar['MaxBonusLevel']['Standard'],
                          niveaux('Archery', 'ArrowRetrieval')[0])]),
            limites('Archery', 'ArcheryLimitBreak')]


def prog_arbaletes():
    C = ADV['Crossbows']['PoweredShot']
    niv = niveaux('Crossbows', 'PoweredShot')
    niv_t = niveaux('Crossbows', 'TrickShot')
    return ['### Tir puissant',
            f"Chaque rang ajoute {fmt(C['RankDamageMultiplier'])} % de dégâts à vos carreaux, sans dépasser "
            f"+{fmt(C['MaxDamage'])} dégâts.",
            tab_rangs(['Dégâts bonus'], niv, [[f"+{fmt((i + 1) * C['RankDamageMultiplier'])} %" for i in range(len(niv))]]),
            '### Tir en ricochet',
            'Tirez en biais contre un bloc : le carreau rebondit et peut toucher une cible. Le nombre maximal de rebonds '
            'dépend du rang.',
            tab_rangs(['Rebonds maximum'], niv_t, [[i + 1 for i in range(len(niv_t))]]),
            limites('Crossbows', 'CrossbowsLimitBreak')]


def prog_acrobaties():
    A = ADV['Acrobatics']
    r, d = A['Roll'], A['Dodge']
    rows = [['Roulade'] + [pct(chance(n, r['ChanceMax'], r['MaxBonusLevel']['Standard'])) for n in LV],
            ['Roulade gracieuse (accroupi)'] + [pct(min(100, 2 * chance(n, r['ChanceMax'], r['MaxBonusLevel']['Standard']))) for n in LV],
            ['Esquive'] + [pct(chance(n, d['ChanceMax'], d['MaxBonusLevel']['Standard'])) for n in LV]]
    return ['### Chances selon le niveau',
            tableau(['Compétence'] + [f'Niv. {n}' for n in LV], rows, droite=range(1, 6))]


def prog_minage():
    M = ADV['Mining']
    dd, ml, bm = M['DoubleDrops'], M['MotherLode'], M['BlastMining']
    niv = niveaux('Mining', 'BlastMining')
    n = len(niv)
    return ['### Chances selon le niveau',
            tab_chances([('Double récolte', dd['ChanceMax'], dd['MaxBonusLevel']['Standard'], 1),
                         ('Filon-mère (récolte triple)', ml['ChanceMax'], ml['MaxBonusLevel']['Standard'],
                          niveaux('Mining', 'MotherLode')[0])]),
            '### Minage explosif',
            tab_rangs(['Minerais en plus', 'Rayon de l’explosion', 'Dégâts subis en moins'], niv,
                      [[f"+{fmt(bm['OreBonus'][f'Rank_{i}'])} %" for i in range(1, n + 1)],
                       [f"+{fmt(bm['BlastRadiusModifier'][f'Rank_{i}'])} bloc(s)" for i in range(1, n + 1)],
                       [f"{fmt(bm['BlastDamageDecrease'][f'Rank_{i}'])} %" for i in range(1, n + 1)]]),
            '### Broyeur', duree_ability('Le Broyeur', niveaux('Mining', 'SuperBreaker')[0])]


def prog_excavation():
    niv = niveaux('Excavation', 'Archaeology')
    out = ['### Archéologie',
           'Chaque trouvaille peut faire apparaître des orbes d’expérience : autant d’orbes que votre rang. Les trésors '
           'eux-mêmes ont chacun un niveau requis (voir plus bas).',
           tab_rangs(['Orbes d’expérience'], niv, [[i + 1 for i in range(len(niv))]]),
           '### Foreur', duree_ability('Le Foreur', niveaux('Excavation', 'GigaDrillBreaker')[0])]
    return out


def prog_herboristerie():
    H = ADV['Herbalism']
    dd, vb, gt, st, hl = H['DoubleDrops'], H['VerdantBounty'], H['GreenThumb'], H['ShroomThumb'], H['HylianLuck']
    niv_fd = niveaux('Herbalism', 'FarmersDiet')
    return ['### Chances selon le niveau',
            tab_chances([('Double récolte', dd['ChanceMax'], dd['MaxBonusLevel']['Standard'], 1),
                         ('Abondance verdoyante (récolte triple)', vb['ChanceMax'], vb['MaxBonusLevel']['Standard'],
                          niveaux('Herbalism', 'VerdantBounty')[0]),
                         ('Main verte (replantation)', gt['ChanceMax'], gt['MaxBonusLevel']['Standard'],
                          niveaux('Herbalism', 'GreenThumb')[0]),
                         ('Doigts à champignons', st['ChanceMax'], st['MaxBonusLevel']['Standard'], 1),
                         ("Chance d'Hylian", hl['ChanceMax'], hl['MaxBonusLevel']['Standard'], 1)]),
            '### Régime du fermier',
            'Chaque rang fait récupérer 1 point de faim de plus avec les aliments issus des cultures.',
            tab_rangs(['Faim en plus'], niv_fd, [[f'+{i + 1}' for i in range(len(niv_fd))]]),
            '### Terre verte', duree_ability('Terre verte', niveaux('Herbalism', 'GreenTerra')[0])]


def prog_bucheronnage():
    W = ADV['Woodcutting']
    hl, cc = W['HarvestLumber'], W['CleanCuts']
    niv_k = niveaux('Woodcutting', 'KnockOnWood')
    return ['### Chances selon le niveau',
            tab_chances([('Double récolte', hl['ChanceMax'], hl['MaxBonusLevel']['Standard'], 1),
                         ('Coupe nette (récolte triple)', cc['ChanceMax'], cc['MaxBonusLevel']['Standard'],
                          niveaux('Woodcutting', 'CleanCuts')[0])]),
            '### Touchons du bois',
            f"Aux niveaux {', '.join(str(n) for n in niv_k)}, l'Abatteur fait tomber de plus en plus d'objets bonus "
            "(pommes, pousses…), puis de l'expérience.",
            '### Abatteur', duree_ability("L'Abatteur", niveaux('Woodcutting', 'TreeFeller')[0])]


def prog_peche():
    F = ADV['Fishing']
    niv_s = niveaux('Fishing', 'Shake')
    niv_m = niveaux('Fishing', 'MasterAngler')
    niv_t = niveaux('Fishing', 'TreasureHunter')
    niv_d = niveaux('Fishing', 'FishermansDiet')
    rar = ['COMMON', 'UNCOMMON', 'RARE', 'EPIC', 'LEGENDARY', 'MYTHIC']
    rar_nom = {'COMMON': 'Commun', 'UNCOMMON': 'Peu commun', 'RARE': 'Rare', 'EPIC': 'Épique',
               'LEGENDARY': 'Légendaire', 'MYTHIC': 'Mythique'}
    taux = FISHING['Item_Drop_Rates']
    return ['### Chasseur de trésors',
            'Chaque rang augmente les chances de remonter des objets rares. Chances (en %) par prise, selon la rareté :',
            tab_rangs([rar_nom[r] for r in rar], niv_t,
                      [[fmt(taux[f'Tier_{i}'][r]) for i in range(1, len(niv_t) + 1)] for r in rar]),
            '### Secousse', 'Chance de faire tomber un objet à un monstre accroché avec la canne.',
            tab_rangs(['Chance'], niv_s, [[f"{fmt(F['ShakeChance'][f'Rank_{i}'])} %" for i in range(1, len(niv_s) + 1)]]),
            '### Maître pêcheur',
            'Chaque rang raccourcit l’attente avant que le poisson morde (encore plus depuis un bateau).',
            tab_rangs([], niv_m, []),
            '### Régime du pêcheur', 'Chaque rang fait récupérer 1 point de faim de plus en mangeant du poisson.',
            tab_rangs(['Faim en plus'], niv_d, [[f'+{i + 1}' for i in range(len(niv_d))]]),
            '### Comprendre l’art de la pêche',
            'L’expérience vanilla récoltée en pêchant est multipliée selon le rang de Chasseur de trésors : '
            + ', '.join(f"×{F['VanillaXPMultiplier'][f'Rank_{i}']}" for i in range(1, len(niv_t) + 1)) + '.']


def prog_alchimie():
    A = ADV['Alchemy']['Catalysis']
    mbl = A['MaxBonusLevel']['Standard']
    niv = niveaux('Alchemy', 'Concoctions')
    rows = [[n, f"×{fmt(A['MinSpeed'] + (A['MaxSpeed'] - A['MinSpeed']) * min(n, mbl) / mbl)}"] for n in (1,) + LV]
    tiers = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight']
    lignes = []
    for i, t in enumerate(tiers):
        ings = POTIONS['Concoctions'].get(f'Tier_{t}_Ingredients') or []
        lignes.append([i + 1, niv[i] if i < len(niv) else '—', ', '.join(sorted((nom_bloc(x) for x in ings), key=ga.tri_cle))])
    return ['### Catalyse',
            f"La vitesse de préparation passe de ×{fmt(A['MinSpeed'])} à ×{fmt(A['MaxSpeed'])} au niveau {mbl}.",
            tableau(['Niveau', 'Vitesse de préparation'], rows, droite=(0, 1)),
            '### Concoctions', 'Ingrédients utilisables dans l’alambic, selon le niveau (chaque rang inclut les précédents).',
            tableau(['Rang', 'Niveau', 'Nouveaux ingrédients'], lignes, droite=(0, 1))]


def prog_reparation():
    R = ADV['Repair']
    rm, sr, af = R['RepairMastery'], R['SuperRepair'], R['ArcaneForging']
    niv = niveaux('Repair', 'ArcaneForging')
    n = len(niv)
    return ['### Chances et bonus selon le niveau',
            tableau(['Compétence'] + [f'Niv. {x}' for x in LV],
                    [['Maîtrise de la forge (solidité en plus)'] + [f"+{pct(chance(x, rm['MaxBonusPercentage'], rm['MaxBonusLevel']['Standard']))}" for x in LV],
                     ['Superbe réparation (réparation double)'] + [pct(chance(x, sr['ChanceMax'], sr['MaxBonusLevel']['Standard'])) if x >= niveaux('Repair', 'SuperRepair')[0] else '—' for x in LV]],
                    droite=range(1, 6)),
            '### Forge arcanique',
            'Chances de garder les enchantements de l’objet réparé, et de les voir diminuer d’un niveau quand ils sont gardés.',
            tab_rangs(['Garder les enchantements', 'Enchantement diminué'], niv,
                      [[f"{fmt(af['Keep_Enchants_Chance'][f'Rank_{i}'])} %" for i in range(1, n + 1)],
                       [f"{fmt(af['Downgrades_Chance'][f'Rank_{i}'])} %" for i in range(1, n + 1)]])]


def prog_recyclage():
    A = ADV['Salvage']['ArcaneSalvage']
    niv_a = niveaux('Salvage', 'ArcaneSalvage')
    niv_s = niveaux('Salvage', 'ScrapCollector')
    n = len(niv_a)
    seuils = {}
    for mat, v in yml('salvage.vanilla.yml')['Salvageables'].items():
        if v.get('MinimumLevel', 0) > 0:
            seuils.setdefault(v['MinimumLevel'], []).append(mat)
    lignes_seuils = []
    for k, v in sorted(seuils.items()):
        mat = 'diamant' if all(m.startswith('DIAMOND') for m in v) else 'netherite' if all(m.startswith('NETHERITE') for m in v) else 'certains objets'
        lignes_seuils.append([k, mat])
    return ['### Collecte de fragments',
            'Chaque rang relève le nombre maximum de matériaux récupérables en une fois, dans la limite des matériaux que contient l’objet recyclé.',
            tab_rangs(['Maximum de matériaux récupérés'], niv_s,
                      [[1 if i == 0 else 2 * (i + 1) for i in range(len(niv_s))]]),
            '### Recyclage arcanique',
            'Chances d’extraire un enchantement dans un livre : en entier, ou en partie (niveau réduit).',
            tab_rangs(['Enchantement entier', 'Enchantement partiel'], niv_a,
                      [[f"{fmt(A['ExtractFullEnchant'][f'Rank_{i}'])} %" for i in range(1, n + 1)],
                       [f"{fmt(A['ExtractPartialEnchant'][f'Rank_{i}'])} %" for i in range(1, n + 1)]]),
            '### Objets qui demandent un niveau',
            'Certains objets ne peuvent être recyclés qu’à partir d’un niveau de Recyclage minimum :',
            tableau(['Niveau de Recyclage', 'Objets en'], lignes_seuils, droite=(0,))]


def prog_fonderie():
    S = ADV['Smelting']
    ss, fm = S['SecondSmelt'], S['FluxMining']
    niv_f = niveaux('Smelting', 'FuelEfficiency')
    niv_u = niveaux('Smelting', 'UnderstandingTheArt')
    mult = S['VanillaXPMultiplier']
    return ['### Chances selon le niveau',
            tab_chances([('Seconde cuisson', ss['ChanceMax'], ss['MaxBonusLevel']['Standard'], 1),
                         ('Minage en flux', fm['Chance'], fm['MaxBonusLevel']['Standard'], 1)]),
            '### Efficacité du combustible',
            tab_rangs(['Durée de combustion'], niv_f, [[f'×{i + 2}' for i in range(len(niv_f))]]),
            '### Comprendre l’art',
            'Multiplie l’expérience vanilla récupérée en cuisant (minerais, nourriture…).',
            tab_rangs(['Expérience vanilla'], niv_u, [[f"×{mult[f'Rank_{i}']}" for i in range(1, len(niv_u) + 1)]])]


PROG = {'epees': prog_epees, 'haches': prog_haches, 'masses': prog_masses, 'lances': prog_lances,
        'tridents': prog_tridents, 'archerie': prog_archerie, 'arbaletes': prog_arbaletes,
        'acrobaties': prog_acrobaties, 'minage': prog_minage, 'excavation': prog_excavation,
        'herboristerie': prog_herboristerie, 'bucheronnage': prog_bucheronnage, 'peche': prog_peche,
        'alchimie': prog_alchimie, 'reparation': prog_reparation, 'recyclage': prog_recyclage,
        'fonderie': prog_fonderie}


# ---------------------------------------------------------------- tableaux d'expérience
def tab_tresors(section, cle_niveau='Level_Requirement', talent=None):
    m = mult_xp(talent or section)
    lignes = []
    for ident, v in TREASURES[section].items():
        niv = v[cle_niveau]['Standard_Mode']
        lignes.append((niv, ga.tri_cle(nom_bloc(ident)), nom_bloc(ident), v['Amount'], v['Drop_Chance'], v['XP'] * m,
                       ', '.join(sorted((nom_bloc(b) for b in v['Drops_From']), key=ga.tri_cle))))
    lignes.sort()
    return tableau(['Trouvaille', 'Quantité', 'Niveau requis', 'Chance (%)', 'XP', 'Trouvée dans'],
                   [[n, a, niv, fmt(ch), fmt(xp), d] for niv, _, n, a, ch, xp, d in lignes], droite=(1, 2, 3, 4))


def tab_tresors_peche():
    rar_nom = {'COMMON': 'Commun', 'UNCOMMON': 'Peu commun', 'RARE': 'Rare', 'EPIC': 'Épique',
               'LEGENDARY': 'Légendaire', 'MYTHIC': 'Mythique'}
    ordre = list(rar_nom)
    lignes = []
    for ident, v in FISHING['Fishing'].items():
        lignes.append((ordre.index(v['Rarity']), ga.tri_cle(nom_bloc(ident)), nom_bloc(ident), v['Amount'],
                       v['XP'] * mult_xp('Fishing'), rar_nom[v['Rarity']]))
    lignes.sort()
    return tableau(['Objet', 'Quantité', 'Rareté', 'XP'], [[n, a, r, fmt(xp)] for _, _, n, a, xp, r in lignes], droite=(1, 3))


def xp_section(slug):
    s = PAR_SLUG[slug]
    cle = s['cle']
    EV = EXP['Experience_Values']
    out = ['## Expérience']
    m = mult_xp(cle)
    if slug in ('minage', 'bucheronnage', 'herboristerie', 'excavation'):
        out.append(f"Chaque bloc cassé rapporte l'expérience indiquée dans {s['nom']} (la plupart des blocs "
                   'posés par un joueur ne donnent rien, pour éviter les fermes). Les blocs absents du tableau ne '
                   "rapportent rien.")
        out.append(tab_xp_blocs(cle))
        if slug == 'excavation':
            out += ['### Trésors', 'Les trésors se trouvent en creusant certains blocs, à partir d’un niveau donné. '
                    'La chance est celle de chaque bloc cassé.', tab_tresors('Excavation')]
        if slug == 'herboristerie':
            out += ["### Trouvailles de la Chance d'Hylian",
                    'Objets trouvés en coupant l’herbe, les fleurs ou les buissons.', tab_tresors('Hylian_Luck', talent='Herbalism')]
    elif slug == 'fonderie':
        out.append("Fonderie est un talent dérivé : l'expérience gagnée en cuisant est répartie à parts égales entre "
                   '**Minage** et **Réparation**. Voici l’expérience rapportée par chaque cuisson (par objet cuit) :')
        mm, mr = mult_xp('Mining'), mult_xp('Repair')
        sm = sorted(((k, v) for k, v in EV['Smelting'].items() if isinstance(v, (int, float)) and v > 0),
                    key=lambda kv: (-kv[1], ga.tri_cle(nom_bloc(kv[0]))))
        out.append(tableau(['Objet cuit', 'XP Minage', 'XP Réparation'],
                           [[nom_bloc(k), fmt(v / 2 * mm), fmt(v / 2 * mr)] for k, v in sm], droite=(1, 2)))
    elif slug == 'recyclage':
        out.append("Recyclage est un talent dérivé : il n'a pas d'expérience propre. Son niveau est la moyenne de vos "
                   'niveaux de **Réparation** et de **Pêche**.')
    elif slug == 'peche':
        f = EV['Fishing']
        out.append('Chaque prise rapporte de l’expérience selon le poisson ; les trésors remontés en rapportent en plus '
                   '(voir ci-dessous).')
        out.append(tableau(['Prise', 'XP'], [[nom_bloc(k), fmt(v * m)] for k, v in sorted(f.items(), key=lambda kv: -kv[1])
                                              if k != 'Shake'] + [['Secousse (objet obtenu sur un monstre)', fmt(f['Shake'] * m)]],
                           droite=(1,)))
        out += ['### Trésors de pêche', tab_tresors_peche()]
    elif slug == 'alchimie':
        st = EV['Alchemy']['Potion_Brewing']
        out.append('Chaque étape de préparation d’une potion à l’alambic rapporte de l’expérience :')
        out.append(tableau(['Étape', 'XP'], [[k.replace('Stage_', 'Étape '), fmt(v * m)] for k, v in st.items() if v],
                           droite=(1,)))
    elif slug == 'reparation':
        r = EV['Repair']
        base = r['Base']
        out.append(f"Expérience gagnée = part de solidité rendue (de 0 à 1) × {fmt(base * m)} × coefficient du matériau × "
                   'coefficient de l’objet (de 0,16 à 8 selon l’objet : plus l’objet est conséquent, plus il rapporte). Pour une réparation complète d’une pioche '
                   f"en fer : {fmt(base * m * r['Iron'])} XP.")
        mats = {'Wood': 'Bois', 'Stone': 'Pierre', 'Copper': 'Cuivre', 'Iron': 'Fer', 'Gold': 'Or', 'Diamond': 'Diamant',
                'Netherite': 'Netherite', 'Leather': 'Cuir', 'String': 'Ficelle', 'Other': 'Autres matériaux'}
        out.append(tableau(['Matériau', 'Coefficient'], [[mats[k], fmt(v)] for k, v in r.items() if k in mats], droite=(1,)))
    elif slug == 'acrobaties':
        a = EV['Acrobatics']
        out.append('L’expérience gagnée est proportionnelle aux dégâts évités ou subis :')
        out.append(tableau(['Action', 'XP par point de dégât'],
                           [['Roulade', fmt(a['Roll'] * m)], ['Chute (sans roulade, sans mourir)', fmt(a['Fall'] * m)],
                            ['Esquive en combat', fmt(a['Dodge'] * m)]], droite=(1,)))
        out.append(f"Des bottes enchantées de Chute amortie multiplient l'expérience de chute par {fmt(a['FeatherFall_Multiplier'])}.")
    else:  # talents de combat
        out.append('Chaque coup qui touche une créature rapporte de l’expérience : **points de vie enlevés × XP par '
                   'point de vie de la créature**. Le détail par créature est sur la page '
                   '[Expérience au combat](/talents/combat/experience-combat/).')
        if slug == 'archerie':
            out.append(f"Pour l'archerie, l'expérience augmente aussi avec la distance de tir ({fmt(EV['Archery']['Distance_Multiplier'] * 100)} % "
                       'par bloc de distance).')
        out.append('Les créatures issues d’un œuf de poule ou d’un portail du Nether ne rapportent aucune expérience.')
    return '\n\n'.join(out)


# ---------------------------------------------------------------- pages
def fiche(s):
    c = COULEUR[s['cat']]
    dd = [('Progresser', s['prog'])]
    if s['active']:
        dd.append(('Compétence active', f"<a href=\"#compétence-active\">{s['active'][0]}</a>"))
    if s['derive']:
        a, b, sa, sb = s['derive']
        dd.append(('Niveau', f'La moyenne de <a href="/talents/{CAT_PAGE[sa]}/{sa}/">{a}</a> et de '
                             f'<a href="/talents/{CAT_PAGE[sb]}/{sb}/">{b}</a>'))
    dd.append(('Commande', f"<code>{s['cmd']}</code>"))
    fav = FAV.get(s['slug'])
    dd.append(('Favori de', ', '.join(f'<a href="/adorations/{n.lower()}/">{n}</a>' for n in fav) if fav else 'aucune divinité'))
    dl = '\n'.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in dd)
    return (f'<div class="fc-fiche" style="--fc-c:{c}">\n<div class="fc-fiche-icones"><img class="fc-bougie" '
            f'src="/pages/talents/{s["icone"]}" alt="{s["nom"]}" title="{s["nom"]}" width="64" height="64" loading="lazy"></div>\n'
            f'<div class="fc-fiche-texte">\n<p class="fc-epithete">{s["epi"]}</p>\n<dl>\n{dl}\n</dl>\n</div>\n</div>')


CAT_PAGE = {s['slug']: s['cat'] for s in SPECS}


def page_talent(s):
    out = ['---', f'title: "{s["nom"]}"',
           f'description: "{s["nom"]} : {s["epi"][0].lower() + s["epi"][1:]} Compétences, niveaux de déblocage et expérience."',
           'sidebar:', f'  order: {s["ordre"]}', '---', '',
           '<!-- Page générée par generators/gen_talents.py depuis la config du serveur ; ne pas l\'éditer à la main. -->',
           '', fiche(s), '']
    if s['derive']:
        out += [f"{s['nom']} est un **talent dérivé** : il ne gagne pas d'expérience par lui-même. Son niveau est la moyenne "
                f"de vos niveaux de {s['derive'][0]} et de {s['derive'][1]} : en progressant dans ces deux talents, vous "
                f"progressez aussi en {s['nom']}.", '']
    out += ['## Compétences', '']
    rows = []
    for nom, eff, sub in s['skills']:
        niv = niveaux(s['cle'], sub)
        deb = f'{niv[0]}' + (f' ({len(niv)} rangs)' if len(niv) > 1 else '')
        rows.append([f'**{nom}**', eff, deb])
    if s['active']:
        n, sub, desc = s['active']
        niv = niveaux(s['cle'], sub)
        rows.insert(0, [f'**{n}** (compétence active)', desc[0].upper() + desc[1:] + '.', str(niv[0])])
    out += [tableau(['Compétence', 'Effet', 'Niveau de déblocage'], rows, droite=(2,)), '']
    if s['active']:
        out += ['## Compétence active', '',
                f"Prenez l'outil du talent en main et faites un **clic droit** : vous préparez la compétence. Frappez "
                'ensuite une créature ou cassez un bloc dans les secondes qui suivent pour la déclencher. '
                'Voir la [présentation des talents](/talents/#compétences-actives).', '']
    out += ['## Progression', '', '\n\n'.join(PROG[s['slug']]()), '', xp_section(s['slug']), '']
    return '\n'.join(out)


def page_xp_combat():
    mult = EXP['Experience_Formula']
    mobs = EXP['Experience_Values']['Combat']['Multiplier']
    lignes = []
    for k, v in mobs.items():
        if k == 'Animals' or v <= 0:
            continue          # multiplicateur 0 : aucune expérience (villageois, golems, bonhomme de neige…)
        lignes.append((nom_mob(k), v * 10 * mult_xp('Swords')))
    lignes.sort(key=lambda t: (-t[1], ga.tri_cle(t[0])))
    out = ['---', 'title: "Expérience au combat"',
           'description: "Combien d\'expérience rapporte chaque créature pour les talents de combat : épées, haches, masses, lances, tridents, archerie et arbalètes."',
           'sidebar:', '  order: 0', '---', '',
           "<!-- Page générée par generators/gen_talents.py depuis la config du serveur ; ne pas l'éditer à la main. -->", '',
           "Les sept talents d'armes ([Épées](/talents/combat/epees/), [Haches](/talents/combat/haches/), "
           '[Masses](/talents/combat/masses/), [Lances](/talents/combat/lances/), [Tridents](/talents/combat/tridents/), '
           '[Archerie](/talents/combat/archerie/) et [Arbalètes](/talents/combat/arbaletes/)) gagnent leur expérience de la '
           'même façon : chaque coup qui touche une créature rapporte',
           '', '> **points de vie enlevés × XP par point de vie de la créature**', '',
           "Les points de vie enlevés ne dépassent jamais la vie restante de la créature. Un zombie rapporte "
           f"{fmt(mobs['Zombie'] * 10 * mult_xp('Swords'))} XP par point de vie : le tuer, avec ses 20 points de vie, rapporte "
           f"{fmt(20 * mobs['Zombie'] * 10 * mult_xp('Swords'))} XP dans le talent de l'arme utilisée.", '',
           f"Les animaux d'élevage rapportent {fmt(mobs['Animals'] * 10 * mult_xp('Swords'))} XP par point de vie. Les créatures "
           "issues d'un œuf de poule ou d'un portail du Nether ne rapportent aucune expérience ; celles des générateurs "
           "de monstres (spawners) en rapportent.", '',
           '## Expérience par point de vie', '',
           tableau(['Créature', 'XP par point de vie'], [[n, fmt(x)] for n, x in lignes], droite=(1,)), '']
    return '\n'.join(out)


def page_index():
    f = EXP['Experience_Formula']['Linear_Values']
    cum, total = {}, 0
    for n in range(0, 100):
        total += xp_niveau(n)
        cum[n + 1] = total
    rows = [[n, fr(xp_niveau(n - 1)), fr(cum[n])]
            for n in (1, 2, 3, 4, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100)]

    def carte(s):
        return (f'<a href="/talents/{s["cat"]}/{s["slug"]}/" style="--fc-c:{COULEUR[s["cat"]]}"><img src="/pages/talents/'
                f'{s["icone"]}" alt="" width="48" height="48" loading="lazy"><span><b>{s["nom"]}</b><small>{s["epi"]}</small>'
                '</span></a>')

    cartes = '\n'.join(carte(s) for s in sorted(SPECS, key=lambda s: (list(COULEUR).index(s['cat']), s['ordre'])))
    actives = [s for s in SPECS if s['active']]
    pa = '\n'.join(f"- <img class=\"shop-ico\" src=\"/pages/talents/{s['icone']}\" alt=\"{s['nom']}\" title=\"{s['nom']}\" "
                   f"width=\"32\" height=\"32\" loading=\"lazy\"> **{s['active'][0]}** "
                   f"([{s['nom']}](/talents/{s['cat']}/{s['slug']}/)) : {s['active'][2]}." for s in actives)
    return f"""---
title: "Les Talents"
description: "Les 17 talents de Fritecraft : combat, récolte et artisanat. Comment ils progressent, leurs compétences, leurs niveaux et leurs tableaux d'expérience."
sidebar:
  order: 0
---

<!-- Page générée par generators/gen_talents.py (tableaux) depuis la config du serveur ; ne pas l'éditer à la main. -->

Les talents récompensent ce que vous faites déjà en jeu. Miner, couper du bois, se battre à l'épée, pêcher, réparer son équipement : chaque action fait gagner de l'expérience dans le talent correspondant. Chaque talent compte **100 niveaux** : en progressant, vous débloquez des compétences qui rendent ces activités plus efficaces : récoltes doublées, dégâts bonus, trésors cachés…

Il n'y a rien à choisir ni à activer : tous les talents progressent en même temps, au fil de votre façon de jouer. Le total de vos niveaux, le **niveau de puissance**, compte pour monter dans les [rangs](/rangs/presentation/), et les [adorations](/fritecraft/adorations/#les-talents-favoris) accélèrent les talents favoris de chaque divinité.

## Les 17 talents

<nav class="fc-cartes" aria-label="Les talents">
{cartes}
</nav>

<p class="fc-legende"><span style="--fc-c:#b02e26">Combat</span><span style="--fc-c:#5e9e2b">Récolte</span><span style="--fc-c:#3ab3da">Artisanat</span></p>

Chaque page de talent présente ses compétences et leurs niveaux de déblocage, la progression de leurs chances et de leurs bonus, et le tableau de l'expérience que rapportent les actions du talent.

## Niveaux et expérience

Pour passer du niveau N au niveau N+1, il faut {fr(f['base'] * 10 + f['multiplier'] * 55)} points d'expérience (XP) au départ, puis {fr(f['multiplier'] * 100)} de plus à chaque niveau. Ces valeurs sont les mêmes pour tous les talents.

{tableau(['Niveau atteint', 'XP pour passer au niveau', 'XP total depuis le début'], rows, droite=(0, 1, 2))}

L'expérience gagnée par action est détaillée sur la page de chaque talent. Pour éviter les fermes abusives, l'XP diminue progressivement (jusqu'à 5 % de sa valeur) quand vous en gagnez beaucoup dans un même talent en 10 minutes ; elle revient à la normale dès que le rythme baisse. Les fermes automatiques ne rapportent rien : seules vos propres actions comptent. Les actions bénéficient des bonus de vos [adorations](/fritecraft/adorations/#les-talents-favoris) : jusqu'à ×3 pour les talents favoris d'une divinité.

## Compétences actives

Six talents ont une compétence active, plus puissante que les autres mais limitée dans le temps. Pour la déclencher :

1. Prenez l'outil du talent en main et faites un **clic droit** : un message indique que vous « préparez » l'outil.
2. Dans les secondes qui suivent, **frappez une créature ou cassez un bloc** : la compétence s'active.
3. Elle dure quelques secondes (de plus en plus longtemps avec le niveau), puis se recharge pendant **4 minutes**.

{pa}

La commande <code>/mcability</code> désactive la préparation au clic droit, pratique pour ne pas déclencher une compétence par erreur. <code>/mccooldown</code> affiche les recharges en cours.

## Talents dérivés

[Recyclage](/talents/artisanat/recyclage/) et [Fonderie](/talents/artisanat/fonderie/) ne se montent pas directement : leur niveau est la moyenne de deux autres talents (Recyclage : Réparation et Pêche ; Fonderie : Minage et Réparation), et l'expérience qu'ils rapportent est partagée entre ces deux talents.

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
"""


def main():
    # nettoyage : on repart d'un dossier propre (pages générées uniquement)
    import shutil
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT).mkdir(parents=True)
    (OUT / 'index.md').write_text(page_index(), encoding='utf-8')
    for s in SPECS:
        d = OUT / s['cat']
        d.mkdir(exist_ok=True)
        (d / f"{s['slug']}.md").write_text(page_talent(s), encoding='utf-8')
    (OUT / 'combat' / 'experience-combat.md').write_text(page_xp_combat(), encoding='utf-8')
    print(f"{len(SPECS)} pages de talents + présentation + XP au combat écrites dans {OUT}")
    if ga.manquants:
        print('noms français manquants :', sorted(ga.manquants))


if __name__ == '__main__':
    main()
