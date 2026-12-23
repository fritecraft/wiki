#!/usr/bin/env python3
"""Génère la section « Succès » du wiki depuis les albums de succès de fritequests.

Usage :  python3 -I generators/gen_succes.py [chemin/vers/succes.yml]

- source : contenu/succes.yml du serveur Test, lui-même écrit par outils/succes_depuis_datapack.py (dépôt fritequests)
- une page par divinité (src/content/docs/succes/<divinite>.md), un tableau par parcours, et un index avec les totaux
- ne PAS éditer ces fichiers à la main : ils sont régénérés
- les succès cachés ne sont pas détaillés, seulement comptés ; les récompenses (provisoires) ne sont pas publiées
- noms et icônes d'objets : gen_adorations.py (dossier public/boutiques/icones)
"""
import collections, html, shutil, sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    ROOT.parent / 'fritecraft_2027/servers/test/data/plugins/fritequests/contenu/succes.yml'
OUT = ROOT / 'src/content/docs/succes'
sys.argv = sys.argv[:1]     # gen_adorations lit aussi sys.argv
sys.path.insert(0, str(ROOT / 'generators'))
import gen_adorations as ga  # noqa: E402

MARQUE = '<!-- Page générée par generators/gen_succes.py depuis le contenu de fritequests : ne pas modifier à la main. -->'
CADRES = {'tache': 'Tâche', 'objectif': 'Objectif', 'defi': 'Défi'}


def cellule(s):
    """Texte sûr dans une case de tableau Markdown."""
    s = html.escape(' '.join(str(s).split()), quote=False)
    for c in '!?:;':     # pas de ponctuation seule en début de ligne
        s = s.replace(f' {c}', f'\u00a0{c}')
    for c in '|*_[]`~':
        s = s.replace(c, f'&#{ord(c)};')
    return s


def image(ident):
    ident = ident.replace('paper modele:', '').removeprefix('minecraft:')
    chemin = ga.icone(ident) if ':' not in ident else None
    return f'<img class="shop-ico" src="{chemin}" alt="" width="32" height="32" loading="lazy"> ' if chemin else ''


def pluriel(n, mot):
    return f'{n} {mot}{"s" if n > 1 else ""}'


def main():
    contenu = yaml.safe_load(SRC.read_text(encoding='utf-8'))
    albums = contenu['albums']
    ordre = sorted(albums, key=lambda a: contenu['groupes'][albums[a]['groupe']]['colonne'])
    pages, index = {}, []
    for rang, ident in enumerate(ordre, start=1):
        div = ident.removeprefix('succes_')
        nom = div.capitalize()
        familles = albums[ident]['familles']
        tous = [s for f in familles for s in f['elements'].values()]
        inconnus = {s['cadre'] for s in tous} - set(CADRES)
        if inconnus:
            sys.exit(f'{ident} : cadre inconnu {inconnus}')
        compte = collections.Counter(s['cadre'] for s in tous)
        caches = sum(bool(s.get('cache')) for s in tous)
        L = ['---', f'title: "Succès de {nom}"',
             f'description: "Les {len(tous)} succès de {nom} sur Fritecraft, rangés par thème."',
             'sidebar:', f'  label: "{nom}"', f'  order: {rang}', '---', '', MARQUE, '',
             f'**{len(tous)} succès** : {pluriel(compte["tache"], "tâche")}, {pluriel(compte["objectif"], "objectif")} '
             f'et {pluriel(compte["defi"], "défi")}'
             + (f', dont {caches} {"cachés" if caches > 1 else "caché"} à découvrir en jeu.' if caches else '.')
             + f' En jeu : `/succes {div}`. Fonctionnement : [présentation des succès](/succes/). '
               f'Sa légende : [{nom}](/lore/{div}/).', '']
        for f in familles:
            visibles = [s for s in f['elements'].values() if not s.get('cache')]
            if not visibles:
                continue
            L += [f'## {cellule(f["nom"])}', '', '| Succès | À faire | Type |', '| --- | --- | --- |']
            L += [f'| {image(s["icone"])}**{cellule(s["nom"])}** | {cellule(s["description"])} | {CADRES[s["cadre"]]} |'
                  for s in visibles]
            L.append('')
        pages[div] = '\n'.join(L)
        bougie = image(contenu['groupes'][albums[ident]['groupe']]['icone'])
        themes = cellule(' · '.join(f['nom'] for f in familles))
        index.append(f'| {bougie}[{nom}](/succes/{div}/) | {themes} | {compte["tache"]} | {compte["objectif"]} '
                     f'| {compte["defi"]} | **{len(tous)}** |')
    total = sum(len(f['elements']) for a in albums.values() for f in a['familles'])
    pages['index'] = '\n'.join([
        '---', 'title: "Succès"',
        'description: "Les succès de Fritecraft, répartis entre les neuf divinités et réunis dans le menu des collections."',
        'sidebar:', '  label: "Présentation"', '  order: 0', '---', '', MARQUE, '',
        f'Fritecraft compte **{total} succès**, répartis entre les **neuf divinités** : à chacune les exploits qui lui '
        'plaisent. Ils remplacent les progrès de Minecraft : l\'écran des progrès du jeu est **vide**, tout se trouve '
        'dans le menu des [collections](/plugins/fritequests/).', '',
        '## Où les voir', '',
        '- **`/collections`** : la rangée de bougies, une par divinité, ouvre ses succès et indique combien vous en avez obtenu.',
        '- **`/succes`** suivi d\'un nom (`/succes hamburgirl`) : ouvre directement les succès de cette divinité.', '',
        '## Comment ça marche', '',
        '- **Trois types**, reconnaissables à la couleur du titre : les **tâches** (blanc), les **objectifs** (vert) et '
        'les **défis** (violet), les plus difficiles. Un défi réussi est annoncé à tout le serveur.',
        '- **Pas d\'ordre imposé** : aucun succès n\'en demande un autre avant. Dans les pages de ce wiki comme dans le '
        'menu, ils sont rangés par thème.',
        '- **Obtenu une fois pour toutes** : un succès obtenu brille dans le menu, et votre progression est la même sur '
        'tous les serveurs de survie.',
        '- **Des paliers par divinité** : une récompense au quart, à la moitié, aux trois quarts, puis quand tous ses '
        'succès sont obtenus.',
        '- **Pas de triche** : ramasser un objet que vous ou un autre joueur avez jeté, ou transformer des lingots en '
        'blocs puis l\'inverse, ne fait pas avancer un succès qui demande d\'obtenir cet objet.',
        '- **Les succès cachés** apparaissent sous la forme d\'une carte vierge jusqu\'à ce que vous les trouviez.', '',
        '## Les succès par divinité', '',
        '| Divinité | Thèmes | Tâches | Objectifs | Défis | Total |', '| --- | --- | ---: | ---: | ---: | ---: |',
        *index, '',
        'Les succès peuvent encore changer avant la réouverture du serveur.', '',
        '## Crédits', '',
        'Une grande partie de ces succès vient de [BlazeandCave\'s Advancements Pack](https://bit.ly/3u9BXTr), de '
        'Cavinator1, dans une version modifiée pour Fritecraft : succès triés, répartis entre les divinités et traduits.',
        ''])
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for nom, texte in pages.items():
        (OUT / f'{nom}.md').write_text(texte.rstrip() + '\n', encoding='utf-8')
    print(f'{len(pages)} pages, {total} succès')
    if ga.manquants_icones:
        print('Sans icône :', ', '.join(sorted(ga.manquants_icones)))


if __name__ == '__main__':
    main()
