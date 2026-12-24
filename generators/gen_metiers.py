#!/usr/bin/env python3
"""Génère la section « Métiers » du wiki : une présentation et une page par métier (tâches possibles, commande de la semaine).

Usage :  python3 generators/gen_metiers.py

Source : code/fritejobs/src/main/resources (metiers.yml, echanges.yml). Images : aperçus de documents/decorations-metiers, copiés
sans leur fond dans public/pages/metiers/. Les paiements ne sont pas publiés tâche par tâche : ils suivent les prix des boutiques.
Les pages générées sont commitées ; ne PAS les éditer à la main. Relancer après chaque changement des métiers.
"""
import shutil, sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_adorations as ga  # noqa: E402
import gen_boutiques as gb   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / 'code/fritejobs/src/main/resources'
APERCUS = ROOT.parent / 'documents/decorations-metiers/apercus'
OUT = ROOT / 'src/content/docs/metiers'
IMAGES = ROOT / 'public/pages/metiers'
DECORATIONS = dict(macon="Muret du maçon", teinturier="Étal de pigments", apiculteur="Étagère à miel", cuisinier="Billot du cuisinier",
                   armurier="Râtelier de l'armurier", libraire="Pile du libraire", eleveur="Nid de la poule", ingenieur="Machine de l'ingénieur",
                   menuisier="Chevalet du menuisier", verrier="Verreries du souffleur", enchanteur="Grimoire de l'enchanteur")
NOTES = {
    'macon': "Une seule tâche de béton en poudre par jour, au plus.",
    'apiculteur': "Deux tâches de fleurs par jour, au plus.",
    'menuisier': "Les portes, les pancartes et les étagères sont demandées dans un bois précis : chêne, sapin et bouleau sortent plus souvent que "
                 "les bois rares. Une tâche de chaque sorte par jour, au plus.",
    'verrier': "Une seule tâche de verre ou de vitres de couleur par jour, au plus.",
}
ENTETE = '<!-- Page générée par generators/gen_metiers.py depuis les réglages de fritejobs : ne pas modifier à la main. -->'


def image(cle):
    """L'aperçu de la décoration, recadré et sans son fond uni."""
    from PIL import Image
    im = Image.open(APERCUS / f'metier_{cle}.png').convert('RGBA')
    fond = im.getpixel((0, 0))
    im.putdata([(0, 0, 0, 0) if px == fond else px for px in im.getdata()])
    im = im.crop(im.getbbox()); im.thumbnail((360, 360), Image.LANCZOS)
    IMAGES.mkdir(parents=True, exist_ok=True)
    im.save(IMAGES / f'{cle}.png', optimize=True)
    return f'/pages/metiers/{cle}.png', im.width, im.height


def main():
    L = ga.lang()
    doc = yaml.safe_load((SRC / 'metiers.yml').read_text(encoding='utf-8'))
    R, C = doc['reglages'], doc['commande-semaine']
    echanges = yaml.safe_load((SRC / 'echanges.yml').read_text(encoding='utf-8'))['rayons']
    titre_cout = next(x for r in echanges.values() for x in r['recompenses'] if 'titre' in x)
    deco_cout = next(x['cout'] for r in echanges.values() for x in r['recompenses'] if x['objet'] == 'fritecraft:metier_macon')
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    cartes = []
    for ordre, (cle, m) in enumerate(doc['metiers'].items(), start=1):
        nom, desc = m['nom'], ' '.join(m['description'])
        chemin, largeur, hauteur = image(cle)
        lignes = []
        for t in m['taches']:
            n, ic = gb.objet(L, t['objet'])
            c = t.get('commande')
            c = '–' if c is False else c if c else t['quantite'] * C['multiplicateur']
            lignes.append((n, ic, t['quantite'], c))
        lignes.sort(key=lambda x: ga.tri_cle(x[0]))
        proposees = m.get('taches-proposees', R['taches-par-jour'])
        rythme = (f"Chaque jour, **{proposees} tâches** sont proposées, et vous terminez **les {R['taches-par-jour']} que vous voulez**."
                  if proposees > R['taches-par-jour'] else f"Chaque jour, **{R['taches-par-jour']} tâches** sont tirées dans cette liste.")
        if cle == 'enchanteur':
            rythme += (" Quatre demandent un livre enchanté, deux un objet magique. Un livre d'un niveau plus haut, ou qui porte d'autres enchantements, "
                       "est accepté aussi ; un livre avec un enchantement de trésor, comme Raccommodage, n'est jamais pris. Les livres les plus "
                       "courants sont demandés plus souvent.")
        note = ' ' + NOTES[cle] if cle in NOTES else ''
        (OUT / f'{cle}.md').write_text(f'''---
title: "{nom}"
description: "Le métier {'d’' if nom[0] in 'AEÉI' else 'de '}{nom} : ses tâches du jour, sa commande de la semaine et sa décoration."
sidebar:
  label: "{nom}"
  order: {ordre}
---

{ENTETE}

<img src="{chemin}" alt="{DECORATIONS[cle]}" width="{largeur // 2}" height="{hauteur // 2}" style="float: right; margin-left: 1rem;">

{desc} Le fonctionnement des métiers est expliqué dans la [présentation](/metiers/).

{rythme}{note}

## Les tâches possibles

La dernière colonne donne la quantité quand l'objet est demandé en [commande de la semaine](/metiers/#la-commande-de-la-semaine).

| Objet | Tâche du jour | Commande de la semaine |
| --- | ---: | ---: |
{chr(10).join(f"| {gb.img(ic)} {n} | {q} | {c} |" for n, ic, q, c in lignes)}

## Les récompenses de l'artisan

- **{DECORATIONS[cle]}** : une décoration réservée aux artisans, contre {deco_cout} jetons d'artisan.
- **Maître {nom}** : un titre à afficher dans le tchat, contre {titre_cout['cout']} jetons, à partir du niveau {titre_cout['niveau']}.
''', encoding='utf-8')
        cartes.append(f'<a href="/metiers/{cle}/" style="--fc-c:{m["couleur"]}"><img src="{gb.objet(L, m["icone"])[1]}" alt="" width="48" height="48"><span><b>{nom}</b><small>{desc}</small></span></a>')
    bonus, limites = doc['bonus-vente'], doc['limites-vente']
    debloque = {R['niveau-remplacement']: "remplacer une tâche par jour", C['niveau']: "commande de la semaine, titre de maître"}
    fact = lambda n: max([f for k, f in limites.items() if int(k) <= n] or [1])
    niveaux = '\n'.join(f"| {n} | {p} | {bonus[n-1]} % | {'×' + str(fact(n)) if fact(n) > 1 else '–'} | {debloque.get(n, '')} |"
                        for n, p in enumerate(doc['niveaux'], start=1))
    (OUT / 'index.md').write_text(f'''---
title: "Métiers"
description: "Les onze métiers d'artisan : livrer des objets chaque jour, remplir les boutiques, gagner des émeraudes et des jetons d'artisan."
sidebar:
  label: "Présentation"
  order: 0
---

{ENTETE}

Un artisan fournit les [boutiques](/boutiques/) de Fritecraft. Chaque jour, son métier lui demande quelques **livraisons** : il apporte les objets, il est payé sur son [compte en banque](/fritecraft/economie/#la-banque), et ce qu'il livre remplit les stocks pour tout le monde.

Les métiers s'ouvrent au rang **Croyant**, dès la fin du tutoriel. Tout se passe dans le menu **`/metiers`**.

<nav class="fc-cartes" aria-label="Les métiers">
{chr(10).join(cartes)}
</nav>

## Choisir ses métiers

Vous exercez **{R['metiers-par-joueur']} métiers** à la fois, et les premiers choix sont gratuits. Ensuite, remplacer un métier coûte **{R['cout-changement']} émeraudes** et ses tâches s'ouvrent le lendemain. Un métier quitté garde son niveau : vous le retrouvez en y revenant.

## Les tâches du jour

- **{R['taches-par-jour']} tâches par métier et par jour**, les mêmes pour tous les joueurs. Elles changent à 4 h du matin (heure de Paris). L'[Enchanteur](/metiers/enchanteur/), lui, en reçoit six et choisit les trois qu'il préfère.
- La première demande souvent un objet **dont les boutiques manquent** : elle rapporte {R['points-manque']} points de métier en plus.
- On livre depuis le menu, d'un clic, **en une ou plusieurs fois**. Chaque livraison est payée tout de suite.
- Seuls les objets neufs comptent : ni usés, ni renommés, ni enchantés (sauf les livres de l'Enchanteur).
- **D'où viennent les objets n'a pas d'importance** : vous pouvez les fabriquer, ou les acheter à un autre joueur.

Une tâche rapporte **jusqu'à deux fois le prix de vente** en boutique, **{R['points-tache']} points de métier** et **{R['jetons-tache']} jeton d'artisan**. Terminer les {R['taches-par-jour']} tâches d'un métier donne {R['points-journee']} points et {R['jetons-journee']} jeton de plus. Les livraisons ne comptent ni dans votre plafond de ventes, ni dans les limites par catégorie.

## La commande de la semaine

À partir du **niveau {C['niveau']}**, chaque métier reçoit aussi une **grosse commande**, du lundi 4 h au lundi suivant. On la livre petit à petit, quand on veut dans la semaine. Elle est payée au prix de vente normal, et rapporte surtout **{C['jetons']} jetons d'artisan** et **{C['points']} points de métier**.

## Les niveaux

Une journée complète rapporte {R['taches-par-jour'] * R['points-tache'] + R['points-journee']} points dans un métier. En montant de niveau, vous **vendez mieux** en boutique les objets que votre métier peut demander :

| Niveau | Points | Bonus de vente | Limites de vente | Débloque |
| ---: | ---: | ---: | :---: | --- |
{niveaux}

Le bonus s'applique aux {R['ventes-avec-bonus']} premières émeraudes de ventes de la journée, pour chaque métier. Il peut être plus petit sur certains objets : une boutique ne rachète jamais un objet plus cher qu'elle ne pourrait le vendre. Les limites de vente multipliées sont celles des catégories, dans les [boutiques](/boutiques/#limites-de-vente).

## Les jetons d'artisan

Le **jeton d'artisan** est un vrai objet : il se garde, se donne et s'échange entre joueurs. Il se dépense dans le menu **`/metiers`**, avec le bouton du bas :

| Récompense | Jetons |
| --- | ---: |
| Parchemins | à partir de {min(x['cout'] for r in echanges.values() for x in r['recompenses'])} |
| Décorations religieuses pour les [autels](/fritecraft/adorations/#les-autels) | 16 à 64 |
| Décoration de votre métier, introuvable ailleurs | {deco_cout} |
| Titre de maître, à partir du niveau {titre_cout['niveau']} du métier | {titre_cout['cout']} |

Si votre sac est plein, les jetons vous attendent : faites de la place, puis ouvrez `/metiers`.
''', encoding='utf-8')
    if ga.manquants_icones: print('Icônes manquantes :', sorted(ga.manquants_icones))
    if ga.manquants: print('Noms manquants :', sorted(ga.manquants))
    print('Pages écrites :', len(cartes) + 1)


if __name__ == '__main__':
    main()
