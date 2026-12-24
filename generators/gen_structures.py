#!/usr/bin/env python3
"""Génère la section « Structures » du wiki : une présentation et une page par famille, avec les images.

Usage :  python3 generators/gen_structures.py [--publier]

Sans --publier, les pages sont des brouillons (visibles avec `npm run dev`, absentes du site construit).
Sources : generators/data/structures.json et public/pages/structures/*.webp, produits par
code/rendu-structures/export_wiki.py (seulement les structures présentes dans le monde ressources).
Les pages générées ne se modifient PAS à la main. Règles : jamais de coordonnées ; créditer les auteurs des structures.
"""
import hashlib
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'src/content/docs/structures'
IMAGES = ROOT / 'public/pages/structures'
BROUILLON = '' if '--publier' in sys.argv else 'draft: true\n'

# famille de l'album -> (adresse de la page, phrase de présentation)
PAGES = {
    'Villages et lieux habités': ('villages', 'Des toits, des lanternes et parfois un bon repas.'),
    'Temples et ruines': ('temples-ruines', 'Ce que les anciens ont laissé derrière eux.'),
    'Vestiges': ('vestiges', 'De petites trouvailles, au détour d\'un chemin.'),
    'Illageois': ('illageois', 'Là où les illageois s\'installent, mieux vaut ne pas venir seul.'),
    'Campements et avant-postes': ('campements', 'Des feux de camp… pas toujours amicaux.'),
    'Donjons et repaires': ('donjons', 'Cryptes, épreuves et repaires : préparez votre équipement.'),
    'Mines et souterrains': ('souterrains', 'Sous vos pieds, il y a du monde.'),
    'Mers et côtes': ('mers', 'À découvrir en bateau, ou en retenant son souffle.'),
    'Nether': ('nether', 'Des constructions au milieu de la lave.'),
    'End': ('end', 'Au bord du vide, tout au bout du voyage.'),
}
# images de couverture des familles, dans la présentation (la première encore présente ; sinon la plus grande)
COUVERTURES = ['tavern_cherry', 'jungle_ruins', 'remnant_taiga_castle', 'illager_barracks', 'badlands_miner_outpost',
               'toxic_lair', 'underground_house', 'conduit_ruin', 'nether_skeleton_camp_warped', 'end_castle']
# fin de l'identifiant -> précision affichée quand une case réunit plusieurs structures
SORTES = {
    'acacia': 'acacia', 'birch': 'bouleau', 'cherry': 'cerisier', 'dark_oak': 'chêne noir', 'desert': 'désert',
    'jungle': 'jungle', 'mangrove': 'palétuvier', 'oak': 'chêne', 'pale': 'jardin pâle', 'snowy': 'neige',
    'spruce': 'sapin', 'swamp': 'marais', 'dappled': 'forêt mouchetée', 'savanna': 'savane', 'taiga': 'taïga',
    'forest': 'forêt', 'default': 'classique', 'crimson': 'forêt carmin', 'warped': 'forêt biscornue',
    'soul': 'vallée des âmes', 'fort': 'forteresse', 'cold': 'eaux froides', 'warm': 'eaux chaudes',
    'mangrove_witch_hut': 'palétuvier', 'dappled_witch_hut': 'forêt mouchetée', 'piglin_camp': 'petit',
    'piglin_camp_collony': 'grand', 'cave_chamber': 'petite', 'cave_chamber_colony': 'colonie',
}


def sorte(nom):
    if nom.startswith('shrine_'):
        return 'nature' if '_biome_' in nom else 'combat'
    for fin in sorted(SORTES, key=len, reverse=True):
        if nom == fin or nom.endswith('_' + fin):
            return SORTES[fin]
    sys.exit(f'{nom} : ajouter sa précision dans SORTES')


def rarete(n):
    return 'Très rare' if n <= 2 else 'Rare' if n <= 10 else 'Peu courante' if n <= 50 else 'Courante'


def carte(im, titre, sous_titre):
    f = IMAGES / f'{im["nom"]}.webp'
    v = hashlib.md5(f.read_bytes()).hexdigest()[:8]
    url = f'/pages/structures/{f.name}?v={v}'
    return (f'<figure><a href="{url}" target="_blank" rel="noopener"><img src="{url}" alt="Aperçu : {escape(titre)}" '
            f'width="{im["largeur"]}" height="{im["hauteur"]}" loading="lazy"></a>'
            f'<figcaption><strong>{escape(titre)}</strong>{sous_titre}</figcaption></figure>')


def page(titre, description, ordre, corps):
    return (f'---\ntitle: "{titre}"\ndescription: "{description}"\n{BROUILLON}sidebar:\n  order: {ordre}\n---\n\n'
            '<!-- Page générée par generators/gen_structures.py : ne pas modifier à la main. -->\n\n' + corps + '\n')


familles = json.loads((ROOT / 'generators/data/structures.json').read_text(encoding='utf-8'))
OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob('*.md'):
    f.unlink()
sommaire, total = [], 0
for ordre, fam in enumerate(familles, 1):
    adresse, phrase = PAGES[fam['nom']]
    seules, groupes = [], []
    for c in sorted(fam['cases'], key=lambda c: c['nom']):
        total += len(c['images'])
        indice = f'<em>« {escape(c["indice"])} »</em>'
        if len(c['images']) <= 2:
            for im in c['images']:
                titre = c['nom'] + (f' ({sorte(im["nom"])})' if len(c['images']) > 1 else '')
                seules.append(carte(im, titre, f'{indice}<small>{rarete(c["nombre"])}</small>'))
        else:
            cartes = [carte(im, sorte(im['nom']).capitalize(), '') for im in c['images']]
            groupes.append(f'## {c["nom"]}\n\n*« {c["indice"]} »* '
                           f'· {rarete(c["nombre"])} · {len(cartes)} versions\n\n<div class="fc-structures">\n' + '\n'.join(cartes) + '\n</div>')
    corps = [phrase]
    if seules:
        corps.append('<div class="fc-structures">\n' + '\n'.join(seules) + '\n</div>')
    corps += groupes
    (OUT / f'{adresse}.md').write_text(page(fam['nom'], phrase, ordre, '\n\n'.join(corps)), encoding='utf-8')
    vedette = max((im for c in fam['cases'] for im in c['images']), 
                  key=lambda im: (im['nom'] in COUVERTURES, im['largeur'] * im['hauteur']))
    f = IMAGES / f'{vedette["nom"]}.webp'
    sommaire.append(f'<figure><a href="/structures/{adresse}/"><img src="/pages/structures/{f.name}?v='
                    f'{hashlib.md5(f.read_bytes()).hexdigest()[:8]}" alt="" width="{vedette["largeur"]}" '
                    f'height="{vedette["hauteur"]}" loading="lazy"></a><figcaption><a href="/structures/{adresse}/">'
                    f'<strong>{fam["nom"]}</strong></a><small>{sum(len(c["images"]) for c in fam["cases"])} aperçus</small>'
                    '</figcaption></figure>')
intro = f'''Pour pimenter l'exploration, Fritecraft ajoute des **structures personnalisées** au **monde ressources** : villages, donjons, ruines et repaires, jusque dans le Nether et l'End. Cette section en montre **{total} aperçus**, pour vous donner envie de partir. À vous de les trouver : aucune coordonnée ici !

<div class="fc-structures">
{chr(10).join(sommaire)}
</div>

## Bon à savoir

- Le jeu **assemble** beaucoup de structures au hasard : celle que vous trouverez aura le même style, mais pas toujours la même forme.
- Certaines structures souterraines sont montrées **en coupe**, sans leur partie haute.
- La rareté est mesurée dans le monde ressources : **très rare** (1 ou 2 pour 100 km²), **rare** (jusqu'à 10), **peu courante** (jusqu'à 50), **courante** (au-delà).
- Vos découvertes s'inscrivent dans votre album : `/structures`.

## Crédits

Les structures montrées ici viennent de [Dungeons and Taverns](https://modrinth.com/datapack/dungeons-and-taverns), créé par **Nova_Ember** et ses contributeurs. Les images ont été réalisées pour le wiki de Fritecraft.'''
(OUT / 'index.md').write_text(page('Les structures', 'Aperçu des villages, donjons et ruines à découvrir dans le monde ressources.', 0, intro), encoding='utf-8')
print(total, 'aperçus,', len(familles), 'familles', '(brouillon)' if BROUILLON else '(publié)')
