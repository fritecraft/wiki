#!/usr/bin/env python3
"""Génère la section « Adorations » du wiki : une page par divinité (offrandes, bénédiction, talents favoris, construction de l'autel).

Usage :  python3 generators/gen_adorations.py [dossier des réglages de fritegods]

Source : les réglages du plugin des adorations (code/fritegods, fichiers divinites.yml, autels.yml et rangs.yml). Avant le 25/12/2026,
cette section listait les actions de l'ancien plugin Jobs.
La page « Adorations » (src/content/docs/fritecraft/adorations.md : dévotion, paliers, autels, fêtes) est écrite à la main : la
relire quand un réglage change.
Les noms français viennent du fichier de langue du jeu 26.3 (téléchargé une fois dans generators/.cache, non commité).
Icônes : rendus d'inventaire de mc.nerothe.com (comme les boutiques), sinon dessinées depuis les textures du client 26.3
(objets plats agrandis, blocs pleins en cube isométrique), dans public/boutiques/icones/.
Ce fichier sert aussi de boîte à outils aux autres générateurs (lang, icone, nom_objet, tri_cle…).
Les pages générées sont commitées ; ne PAS les éditer à la main.
"""
import io, json, re, shutil, sys, urllib.error, urllib.request, zipfile
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / 'code/fritegods/fritegods-plugin/src/main/resources'
OUT = ROOT / 'src/content/docs/adorations'
CACHE = ROOT / 'generators/.cache/fr_fr_26.3.json'
VERSION = '26.3'
ICONES = ROOT / 'public/boutiques/icones'      # dossier partagé avec la section Boutiques
ICON_URL = 'https://mc.nerothe.com/img/{v}/minecraft_{i}.png'
ICON_VERSIONS = ('1.21.4', '1.21.8', '1.21.11')  # rendus d'inventaire disponibles (26.x absent)
JAR = ROOT / 'generators/.cache/client-26.3.jar'
# identifiant d'action -> identifiant de l'objet dont on affiche l'icône (blocs sans objet, anciens noms)
ICON_ALIAS = {'beetroots': 'beetroot', 'carrots': 'carrot', 'potatoes': 'potato', 'cocoa': 'cocoa_beans',
              'sweet_berry_bush': 'sweet_berries', 'end_crystal_spawn_egg': 'end_crystal'}
CUBES = {'potent_sulfur'}   # blocs pleins à dessiner en cube isométrique quand il n'existe pas de rendu

DIVINITES = [  # identifiant de fritegods -> domaine en une phrase
    ('fritegirl', "Combat, force et magie."),
    ('hamburgirl', "Barbarie, résistance et terre."),
    ('nuggetsgirl', "Paix, commerce, calme et agilité."),
    ('soupegirl', "Réparation, feu et Nether."),
    ('sodagirl', "Eau, océan, pêche et potions."),
    ('candygirl', "Ruse, discrétion et l'End."),
    ('flurrygirl', "Minage, TNT, glace et neige."),
    ('chocogirl', "Bois, forêts, tir à l'arc et montures."),
    ('hollowgirl', "Faim, mort et malédictions."),
]
TALENTS = {  # identifiant mcMMO -> (nom, page)
    'acrobatics': ('Acrobaties', 'combat/acrobaties'), 'alchemy': ('Alchimie', 'artisanat/alchimie'), 'archery': ('Archerie', 'combat/archerie'),
    'axes': ('Haches', 'combat/haches'), 'crossbows': ('Arbalètes', 'combat/arbaletes'), 'excavation': ('Excavation', 'recolte/excavation'),
    'fishing': ('Pêche', 'recolte/peche'), 'herbalism': ('Herboristerie', 'recolte/herboristerie'), 'maces': ('Masses', 'combat/masses'),
    'mining': ('Minage', 'recolte/minage'), 'repair': ('Réparation', 'artisanat/reparation'), 'smelting': ('Fonderie', 'artisanat/fonderie'),
    'spears': ('Lances', 'combat/lances'), 'swords': ('Épées', 'combat/epees'), 'tridents': ('Tridents', 'combat/tridents'),
    'woodcutting': ('Bûcheronnage', 'recolte/bucheronnage'),
}
# Icône affichée pour un matériau écrit avec « * » ou sans rendu d'objet.
ICONES_MATERIAUX = {'*_planks': 'oak_planks', 'stripped_*': 'stripped_oak_log', 'potted_*_sapling': 'oak_sapling', '*_shelf': 'oak_shelf',
                    '*shulker_box': 'shulker_box', 'water_cauldron': 'cauldron', 'lava_cauldron': 'cauldron'}


def lang():
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        def g(u):
            req = urllib.request.Request(u, headers={'User-Agent': 'fritecraft-wiki'})
            with urllib.request.urlopen(req, timeout=60) as r: return r.read()
        m = json.loads(g("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"))
        e = next(v for v in m['versions'] if v['id'] == VERSION)
        idx = json.loads(g(json.loads(g(e['url']))['assetIndex']['url']))
        h = idx['objects']['minecraft/lang/fr_fr.json']['hash']
        CACHE.write_bytes(g(f"https://resources.download.minecraft.net/{h[:2]}/{h}"))
    return json.loads(CACHE.read_text(encoding='utf-8'))


_zip = None


def jar():
    global _zip
    if _zip is None:
        if not JAR.exists():
            def g(u):
                req = urllib.request.Request(u, headers={'User-Agent': 'fritecraft-wiki'})
                with urllib.request.urlopen(req, timeout=120) as r: return r.read()
            m = json.loads(g("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"))
            e = next(v for v in m['versions'] if v['id'] == VERSION)
            JAR.write_bytes(g(json.loads(g(e['url']))['downloads']['client']['url']))
        _zip = zipfile.ZipFile(JAR)
    return _zip


def texture(i):
    from PIL import Image
    z = jar()
    for d in ('item', 'block'):
        n = f'assets/minecraft/textures/{d}/{i}.png'
        if n in z.namelist():
            im = Image.open(io.BytesIO(z.read(n))).convert('RGBA')
            return im.crop((0, 0, im.width, im.width)) if im.height > im.width else im, d
    return None, None


def cube(im):
    """Cube isométrique 64x64 : dessus clair, face gauche sombre, face droite moyenne (même texture sur les trois faces)."""
    from PIL import Image
    t = im.resize((16, 16), Image.NEAREST)
    out = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    faces = [  # origine, axe u, axe v, luminosité
        ((32, 6), (28, 14), (-28, 14), 1.15),    # dessus
        ((4, 20), (28, 14), (0, 28), 0.7),       # gauche
        ((32, 34), (28, -14), (0, 28), 0.85),    # droite
    ]
    n = 160
    for o, au, av, k in faces:
        for i in range(n):
            for j in range(n):
                u, v = (i + 0.5) / n, (j + 0.5) / n
                x, y = int(o[0] + au[0] * u + av[0] * v), int(o[1] + au[1] * u + av[1] * v)
                c = t.getpixel((int(u * 16), int(v * 16)))
                if c[3] and 0 <= x < 64 and 0 <= y < 64:
                    out.putpixel((x, y), (min(255, int(c[0] * k)), min(255, int(c[1] * k)), min(255, int(c[2] * k)), 255))
    return out


def icone(ident):
    """Chemin web de l'icône de l'objet (téléchargée ou dessinée une fois), ou None."""
    i = ICON_ALIAS.get(ident, ident)
    f = ICONES / f'{i}.png'
    if not f.exists():
        ICONES.mkdir(parents=True, exist_ok=True)
        for v in ICON_VERSIONS:
            try:
                req = urllib.request.Request(ICON_URL.format(v=v, i=i), headers={'User-Agent': 'wiki-icons'})
                with urllib.request.urlopen(req, timeout=60) as r: f.write_bytes(r.read())
                break
            except urllib.error.HTTPError:
                continue
        if not f.exists():
            im, kind = texture(i)
            if im is None:
                manquants_icones.add(ident); return None
            from PIL import Image
            (cube(im) if i in CUBES else im.resize((64, 64), Image.NEAREST)).save(f)
    return f'/boutiques/icones/{f.name}'


def roman(L, n):
    return L.get(f'enchantment.level.{n}', str(n))


manquants = set()
manquants_icones = set()


def nom_objet(L, ident):
    k = ident.lower()
    if k.startswith('music_disc_') and f'item.minecraft.{k}.desc' in L:
        return 'Disque : ' + L[f'item.minecraft.{k}.desc']
    for p in ('item', 'block', 'entity'):
        if f'{p}.minecraft.{k}' in L: return L[f'{p}.minecraft.{k}']
    manquants.add(ident)
    return ident


def fmt(x):
    s = f'{x:.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def tri_cle(s):
    import unicodedata
    return unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()


def img(ident):
    ic = icone(ident)
    return f'<img class="shop-ico" src="{ic}" alt="" width="32" height="32" loading="lazy"> ' if ic else ''


def materiau(L, noms, ident):
    """« icône nom » d'un matériau d'autel, ou d'un objet religieux (fritecraft:…)."""
    if ident.startswith('fritecraft:'):
        return noms[ident]
    ic = ICONES_MATERIAUX.get(ident, ident.removeprefix('potted_'))
    return img(ic) + (noms.get(ident) or nom_objet(L, ident))


def page(L, ordre, cle, domaine, div, autel, rangs, reglages):
    nom, points = div['nom'], autel.get('points-offrande', reglages['points-offrande'])
    couleur = div['bougie']
    favoris = [f"[{TALENTS[f][0]}](/talents/{TALENTS[f][1]}/)" for f in div['favoris'] if f in TALENTS]
    effet = L[f"effect.minecraft.{autel['benediction']}"] if autel.get('benediction') else None
    offrandes = sorted(((nom_objet(L, o), o, q) for o, q in autel['offrandes'].items()), key=lambda x: tri_cle(x[0]))
    mat = rangs['divinites'][cle]
    liste = lambda ids: '\n'.join('- ' + materiau(L, rangs['noms'], i) for i in ids)
    lignes = [f'| Bougie de son autel | {img(couleur + "_candle")}{nom_objet(L, couleur + "_candle")} |',
              f'| Bénédiction | {effet or "aucune pour le moment"} |',
              f"| Talents favoris | {', '.join(favoris) or 'aucun'} |",
              f'| Une offrande | {points} points de dévotion |']
    note = ("\n\nHollowgirl ne confie ni service ni quête, et n'a pas de jour sacré : ses offrandes rapportent davantage en échange."
            if cle == 'hollowgirl' else '')
    (OUT / f'{cle}.md').write_text(f'''---
title: "Adoration de {nom}"
description: "Les offrandes que désire {nom}, sa bénédiction, ses talents favoris et les matériaux de son autel."
sidebar:
  label: "{nom}"
  order: {ordre}
---

<!-- Page générée par generators/gen_adorations.py depuis les réglages de fritegods : ne pas modifier à la main. -->

{domaine} Retrouvez la déesse sur [sa page](/lore/{cle}/), et le fonctionnement de la dévotion, des autels et des fêtes dans la page [Adorations](/fritecraft/adorations/).

| | |
| --- | --- |
{chr(10).join(lignes)}{note}

## Ses offrandes

Chaque jour, {nom} désire **une** de ces offrandes, la même pour tous les joueurs. Un clic droit sur son autel vous dit laquelle.

| Offrande | Quantité |
| --- | ---: |
{chr(10).join(f"| {img(o)}{n} | {q} |" for n, o, q in offrandes)}

## Construire son autel

Pour élever le rang d'un autel de {nom}, entourez-le de ces matériaux. Les quantités sont dans la page [Adorations](/fritecraft/adorations/#le-rang-dun-autel). Les escaliers, les dalles et les murets d'un bloc sacré comptent aussi.

### Blocs sacrés

{liste(mat['sacres'])}
- Béton, laine et terre cuite émaillée de la couleur de sa bougie

### Ornements

{liste(mat['ornements'])}
- Verre, vitres, tapis et bannières de la couleur de sa bougie

### Relique

Il en faut une pour un Temple, au choix :

{liste(mat['reliques'])}
''', encoding='utf-8')
    return nom, domaine, effet, couleur


def main():
    lire = lambda f: yaml.safe_load((SRC / f).read_text(encoding='utf-8'))
    divinites, autels, rangs = lire('divinites.yml')['divinites'], lire('autels.yml'), lire('rangs.yml')
    L = lang()
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    index = [page(L, n, cle, domaine, divinites[cle], autels['divinites'][cle], rangs, autels['reglages'])
             for n, (cle, domaine) in enumerate(DIVINITES, start=1)]
    tableau = '\n'.join(f'| {img(couleur + "_candle")}[{nom}](/adorations/{nom.lower()}/) | {domaine} | {effet or "–"} |'
                        for nom, domaine, effet, couleur in index)
    (OUT / 'index.md').write_text(f'''---
title: "Les autels des divinités"
description: "Ce que chaque divinité désire en offrande, sa bénédiction et les matériaux de son autel."
sidebar:
  label: "Présentation"
  order: 0
---

<!-- Page générée par generators/gen_adorations.py depuis les réglages de fritegods : ne pas modifier à la main. -->

Chaque divinité a ses offrandes préférées, sa bénédiction et les matériaux qui lui plaisent autour de son autel. Une page par divinité les réunit. Le fonctionnement de la dévotion, des autels et des fêtes est expliqué dans la page [Adorations](/fritecraft/adorations/).

| Divinité | Domaine | Bénédiction |
| --- | --- | --- |
{tableau}
''', encoding='utf-8')
    if manquants_icones:
        print('Icônes introuvables (lignes sans icône) :', ', '.join(sorted(manquants_icones)))
    if manquants:
        print('Noms français manquants (affichés tels quels) :', ', '.join(sorted(manquants)))
    print('Pages écrites :', len(index) + 1)


if __name__ == '__main__':
    main()
