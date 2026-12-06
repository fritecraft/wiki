#!/usr/bin/env python3
"""Génère la page « Ressources du monde » du wiki : minerais, générateurs, coffres-forts, butin et structures.

Usage :  python3 generators/gen_monde_ressources.py [statistiques.json] [--publier]

Source : generators/data/stats_monde_ressources.json, produit par code/worldgen/stats_monde.py à partir d'un monde
généré (mesures faites sur les fichiers du monde : comptes exacts pour les minerais, les générateurs, les coffres-forts
et les structures ; espérance calculée à partir des tables de butin pour le contenu des coffres).
La page est publiée en BROUILLON (`draft: true`, absente du site) tant que John n'a pas validé le monde mesuré ;
la publier avec l'option --publier. La page est commitée ; ne PAS l'éditer à la main :
relancer ce script après chaque nouvelle mesure.
Noms français d'objets : mêmes fonctions que la section Adorations (gen_adorations.py).
"""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_adorations as ga  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
SRC = Path(ARGS[0]) if ARGS else ROOT / 'generators/data/stats_monde_ressources.json'
OUT = ROOT / 'src/content/docs/aventures/ressources-du-monde.md'
BROUILLON = '--publier' not in sys.argv  # sans --publier : brouillon (draft: true), la page n'est pas dans le site

COULEURS = {'charbon': '#6b6b6b', 'fer': '#d8a47f', 'cuivre': '#e07b39', 'or': '#ffd23f', 'lapis-lazuli': '#3d5be0',
            'redstone': '#e03d3d', 'diamant': '#4fe3e8', 'émeraude': '#41d96d', 'or du Nether': '#e8b830',
            'quartz': '#e9e2d0', 'débris antiques': '#b07a64'}
RARETES = [('exquis', 'Exquis', '#8FE39B'), ('rare', 'Rare', '#63B3FF'), ('exotique', 'Exotique', '#C78BFF'),
           ('epique', 'Épique', '#FF8FD1'), ('anormal', 'Anormal', '#FF6161'), ('legendaire', 'Légendaire', '#FFC23D'),
           ('unique', 'Unique', '#4FE0C8')]
DIMENSIONS = [('overworld', 'Overworld'), ('the_nether', 'Nether'), ('the_end', 'End')]
CREATURES = {'zombie': 'Zombie', 'skeleton': 'Squelette', 'spider': 'Araignée', 'cave_spider': 'Araignée bleue',
             'silverfish': 'Poisson d\'argent', 'blaze': 'Blaze', 'creeper': 'Creeper', 'stray': 'Vagabond',
             'drowned': 'Noyé', 'magma_cube': 'Cube de magma', 'husk': 'Zombie momifié'}
PRECIEUX = ['diamond', 'emerald', 'netherite_scrap', 'netherite_upgrade_smithing_template', 'golden_apple',
            'enchanted_golden_apple', 'experience_bottle', 'ender_pearl', 'heart_of_the_sea', 'totem_of_undying']


MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre',
        'décembre']


def date_fr(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day}{"er" if d.day == 1 else ""} {MOIS[d.month - 1]} {d.year}'


def nombre(n):
    """12345 -> '12 345' (espace insécable fine)."""
    return f'{int(round(n)):,}'.replace(',', ' ')


def dec(x, chiffres=1):
    return f'{x:.{chiffres}f}'.replace('.', ',')


def tranches(profil):
    """[(couche du bas, nombre)] triées ; la tranche couvre 16 couches."""
    return sorted((int(y), n) for y, n in profil.items())


def pic(profil):
    t = tranches(profil)
    # meilleures couches : la tranche la plus riche, avec ses voisines si elles sont presque aussi riches
    y, n = max(t, key=lambda x: x[1])
    return y, y + 15


def histogramme(profil, couleur, titre, ymin, ymax):
    """Mini histogramme SVG (une barre par tranche de 16 couches) avec la hauteur en abscisse."""
    t = dict(tranches(profil))
    bas = list(range(ymin, ymax, 16))
    maxi = max(t.values()) or 1
    w, h, marge = 320, 96, 16
    larg = (w - 2 * marge) / len(bas)
    barres = []
    for i, y in enumerate(bas):
        v = t.get(y, 0)
        if v <= 0:
            continue
        hb = max(1.0, (h - 36) * v / maxi)
        barres.append(f'<rect x="{marge + i * larg:.1f}" y="{h - 20 - hb:.1f}" width="{larg - 0.6:.1f}" height="{hb:.1f}"'
                      f' fill="{couleur}"><title>couches {y} à {y + 15} : {nombre(v)}</title></rect>')
    axe = (f'<text x="{marge}" y="{h - 6}" font-size="10" fill="currentColor">{ymin}</text>'
           f'<text x="{w - marge}" y="{h - 6}" font-size="10" fill="currentColor" text-anchor="end">{ymax}</text>'
           f'<text x="{w / 2}" y="{h - 6}" font-size="10" fill="currentColor" text-anchor="middle">hauteur (couche)</text>')
    return (f'<figure style="margin:0"><svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{titre}">'
            f'<line x1="{marge}" y1="{h - 20}" x2="{w - marge}" y2="{h - 20}" stroke="currentColor" opacity=".4"/>'
            + ''.join(barres) + axe + f'</svg><figcaption style="text-align:center"><b>{titre}</b></figcaption></figure>')


# minerais propres à chaque dimension (quelques blocs d'or du Nether se glissent dans l'Overworld : ignorés)
DE_LA_DIMENSION = {'overworld': {'charbon', 'fer', 'cuivre', 'or', 'lapis-lazuli', 'redstone', 'diamant', 'émeraude'},
                   'the_nether': {'or du Nether', 'quartz', 'débris antiques'}}


def minerais(d, dim):
    return {n: p for n, p in d['minerais'].items() if n in DE_LA_DIMENSION[dim]}


def tableau_minerais(d, km2, dim):
    lignes = ['| Minerai | Blocs dans le monde | Par km² | Meilleures couches |', '| --- | ---: | ---: | --- |']
    for nom, profil in sorted(minerais(d, dim).items(), key=lambda x: -sum(x[1].values())):
        total = sum(profil.values())
        bas, haut = pic(profil)
        lignes.append(f'| **{nom[0].upper() + nom[1:]}** | {nombre(total)} | {nombre(total / km2)} | {bas} à {haut} |')
    return '\n'.join(lignes)


def grille(d, dim, ymin, ymax):
    figs = [histogramme(p, COULEURS.get(n, '#888'), n[0].upper() + n[1:], ymin, ymax)
            for n, p in sorted(minerais(d, dim).items(), key=lambda x: -sum(x[1].values()))]
    return ('<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem">'
            + ''.join(figs) + '</div>')


def main():
    s = json.loads(SRC.read_text(encoding='utf-8'))
    km2 = s['km2']
    L = ga.lang()
    dims = s['dimensions']
    ow, ne, en = dims['overworld'], dims['the_nether'], dims['the_end']

    corps = []
    corps.append(f'''Chiffres mesurés sur un monde de **{nombre(s["rayon"] * 2)} × {nombre(s["rayon"] * 2)} blocs** par dimension, soit **{nombre(km2)} km²** : les minerais, les générateurs, les coffres-forts et les structures sont **comptés bloc par bloc** dans les fichiers du monde ; le contenu des coffres est une **estimation** calculée à partir de leurs tables de butin (chaque coffre tire son contenu à sa première ouverture). Mesure du {date_fr(s["date"])}.''')

    corps.append('## Minerais de l\'Overworld')
    corps.append('Nombre de **blocs** de minerai dans tout le monde (les filons de 1 à 10 blocs comptent chaque bloc). La plupart des minerais précieux se trouvent en profondeur ; les histogrammes montrent le nombre de blocs par tranche de 16 couches.')
    corps.append(tableau_minerais(ow, km2, 'overworld'))
    corps.append(grille(ow, 'overworld', -64, 320))

    if 'minerais' in ne:
        corps.append('## Minerais du Nether')
        corps.append(tableau_minerais(ne, km2, 'the_nether'))
        corps.append(grille(ne, 'the_nether', 0, 256))

    # générateurs
    corps.append('## Générateurs, épreuves et coffres-forts')
    corps.append('Générateurs de créatures (spawners), générateurs d\'épreuve (*trial spawners*) et coffres-forts d\'épreuve (*vaults*) **naturels**, dans les donjons, les mines, les forteresses, les chambres des épreuves et les structures ajoutées. Ils sont scellés par Hollowgirl : voir [Spawners et grimoires](/aventures/spawners/).')
    lignes = ['| | Générateurs de créatures | Générateurs d\'épreuve | Coffres-forts d\'épreuve | Coffres à butin |', '| --- | ---: | ---: | ---: | ---: |']
    for cle, nom in DIMENSIONS:
        d = dims[cle]
        lignes.append(f'| **{nom}** | {nombre(sum(d["spawners"].values()))} ({dec(sum(d["spawners"].values()) / km2)} / km²) '
                      f'| {nombre(d["trial_spawners"])} | {nombre(d["vaults"])} | {nombre(sum(d["conteneurs"].values()))} |')
    corps.append('\n'.join(lignes))
    repart = ', '.join(f'{CREATURES.get(c, c.replace("_", " ").capitalize())} {nombre(n)}'
                       for c, n in sorted(ow['spawners'].items(), key=lambda x: -x[1])[:6])
    corps.append(f'Répartition des générateurs de l\'Overworld : {repart}.')

    # butin
    corps.append('## Butin des coffres (estimation)')
    corps.append('Nombre d\'objets attendu dans **tous les coffres non ouverts** du monde, classés par rareté (comme dans le jeu : les objets Inutiles et Communs ne sont pas comptés). C\'est une espérance : le contenu réel varie d\'un coffre à l\'autre.')
    lignes = ['| Rareté | ' + ' | '.join(n for _, n in DIMENSIONS) + ' |', '| --- | ' + ' | '.join('---:' for _ in DIMENSIONS) + ' |']
    for rid, rnom, coul in RARETES:
        vals = [dims[c].get('butin_par_rarete', {}).get(rid, 0) for c, _ in DIMENSIONS]
        if any(vals):
            lignes.append(f'| <span style="color:{coul}"><b>{rnom}</b></span> | ' + ' | '.join(nombre(v) for v in vals) + ' |')
    corps.append('\n'.join(lignes))
    corps.append('Quelques objets précieux, en nombre attendu dans les coffres :')
    lignes = ['| Objet | ' + ' | '.join(n for _, n in DIMENSIONS) + ' |', '| --- | ' + ' | '.join('---:' for _ in DIMENSIONS) + ' |']
    for ident in PRECIEUX:
        vals = [dims[c].get('butin', {}).get(ident, 0) for c, _ in DIMENSIONS]
        if any(vals):
            ico = ga.icone(ident)
            im = f'<img src="{ico}" alt="" width="24" height="24" style="vertical-align:middle;display:inline;margin-right:.4rem">' if ico else ''
            lignes.append(f'| {im}{ga.nom_objet(L, ident)} | ' + ' | '.join(nombre(v) if v else '—' for v in vals) + ' |')
    corps.append('\n'.join(lignes))

    # structures
    corps.append('## Structures')
    corps.append('Nombre de structures marquantes générées. Les petites (puits, camps, ruines de grotte…) ne sont pas comptées.')
    for cle, nom in DIMENSIONS:
        st = dims[cle].get('structures') or {}
        if not st:
            continue
        corps.append(f'### {nom}')
        lignes = ['| Structure | Nombre | Par km² |', '| --- | ---: | ---: |']
        for lib, n in sorted(st.items(), key=lambda x: (-x[1], x[0])):
            lignes.append(f'| {lib} | {nombre(n)} | {dec(n / km2, 2)} |')
        corps.append('\n'.join(lignes))

    corps.append('## Compter autour de soi : les parchemins de prospection')
    corps.append('Trois **parchemins de prospection** (petit, moyen, grand, à usage unique) donnent un relevé des alentours : le nombre de blocs de diamant, d\'émeraude, de débris antiques et d\'or, de générateurs, de coffres-forts d\'épreuve et de coffres non ouverts, avec le nombre d\'objets de leur butin selon la rareté. Des **nombres seulement** : jamais de coordonnées ni de distances. Ils s\'achètent dans la boutique **Parchemins et grimoires** (`/shop`).')

    front = '---\ntitle: "Ressources du monde"\ndescription: "Minerais, générateurs, coffres-forts, butin et structures du monde : les chiffres mesurés."\n'
    if BROUILLON:
        front += 'draft: true\n'
    front += '---\n\n<!-- Page générée par generators/gen_monde_ressources.py depuis stats_monde_ressources.json : ne pas modifier à la main. -->\n\n'
    OUT.write_text(front + '\n\n'.join(corps) + '\n', encoding='utf-8')
    print('écrit', OUT, f'({len("".join(corps))} caractères, brouillon={BROUILLON})')


if __name__ == '__main__':
    main()
