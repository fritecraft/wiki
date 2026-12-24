#!/usr/bin/env python3
"""Génère la section « Rangs » du wiki : une page de présentation et une page par cercle.

Usage :  python3 generators/gen_rangs.py

Source : code/rangs/rangs.yml (source unique des rangs, la même qui produit la config du serveur ; voir
code/rangs/README.md). Les quantités d'offrandes sont calculées par code/rangs/generate.py (mêmes règles).
Noms français et icônes : comme la section Adorations (fichier de langue du jeu 26.3, icônes partagées dans
public/boutiques/icones/). Les pages générées sont commitées ; ne PAS les éditer à la main.

Règles éditoriales (John, 29/11/2026) : wiki pour les joueurs ; pas d'ancien système, pas de groupes du staff,
pas de noms de plugins ; commandes utiles bienvenues.
"""
import hashlib
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CODE = ROOT.parent / 'code/rangs'
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(ROOT / 'generators'))
import generate as rg          # noqa: E402  (code/rangs/generate.py : règles de calcul des offrandes)
import gen_adorations as ga    # noqa: E402  (noms français et icônes)

OUT = ROOT / 'src/content/docs/rangs'
NOTES_OBJETS = {'emerald_ore': ' (Toucher de soie)'}
DIVINITES = [  # clé de rangs.yml -> (nom, page d'adoration)
    ('nuggetsgirl', 'Nuggetsgirl'), ('fritegirl', 'Fritegirl'), ('hamburgirl', 'Hamburgirl'),
    ('soupegirl', 'Soupegirl'), ('sodagirl', 'Sodagirl'), ('candygirl', 'Candygirl'),
    ('flurrygirl', 'Flurrygirl'), ('chocogirl', 'Chocogirl'), ('hollowgirl', 'Hollowgirl'),
]
PAGES = [  # page -> (cercles affichés, slug, phrase d'introduction)
    ('parvis', ['parvis'], "Les premiers pas sur le serveur : on apprend les bases et on découvre les mondes. "
     "Les offrandes sont simples, et les adorations ne sont pas encore demandées."),
    ('monastere', ['monastere'], "Le joueur s'installe et commence à servir les divinités. À partir du Moine, "
     "chaque rang demande une <b>offrande aux neuf divinités</b> et un niveau dans au moins une adoration."),
    ('paroisse', ['paroisse'], "Le joueur sert la communauté. Les offrandes viennent surtout du Nether, et le "
     "total des neuf adorations entre en jeu."),
    ('diocese', ['diocese'], "Les rangs des vétérans : il faut affronter les grands boss et explorer l'End."),
    ('mysteres', ['mysteres', 'sommet'], "Le dernier cercle, réservé aux joueurs qui ont poussé une adoration très "
     "loin. Les offrandes demandent des objets rares, et le Pontife est le plus haut rang du serveur."),
]


def nombre(n):
    return f"{n:,}".replace(",", " ")


def img(ident):
    if ident.startswith('fritecraft:'):
        return ''
    chemin = ga.icone(ident)
    if not chemin:
        return ''
    f = ROOT / 'public' / chemin.lstrip('/')
    v = hashlib.md5(f.read_bytes()).hexdigest()[:8]
    return f'<img class="shop-ico" src="{chemin}?v={v}" alt="" width="32" height="32" loading="lazy"> '


def nom(L, doc, ident):
    if ident.startswith('fritecraft:'):
        return doc['noms_objets'][ident]
    n = ga.nom_objet(L, ident)
    return n + NOTES_OBJETS.get(ident, '')


def objet(L, doc, ident, q=None):
    txt = f"{img(ident)}{nom(L, doc, ident)}"
    return f"{txt} ×{q}" if q is not None else txt


def case(L, doc, ident, q):
    """Case d'un tableau d'offrandes : icône de l'objet + quantité (nom au survol)."""
    n = nom(L, doc, ident).replace('"', "'")
    icone = img(ident)
    if not icone:   # objets Fritecraft sans icône : le nom reste visible dans la case
        return f'<b>{q}</b> {n}'
    return f'<span title="{n}">{icone}<b>{q}</b></span>'


def adorations(r):
    out = []
    if r.get('adoration_meilleure'):
        out.append(f"niveau {r['adoration_meilleure']}")
    if r.get('adoration_total'):
        out.append(f"total {r['adoration_total']}")
    return ', '.join(out) or '–'


def exploit(r):
    stats = [rg.stat_fr(s, []) for s in r.get('stats') or []]
    if r.get('tutoriel'):
        stats.insert(0, 'terminer le tutoriel')
    t = ', '.join(stats)
    return (t[0].upper() + t[1:]) if t else '–'


def temps(r):
    return rg.duree(r['temps_h']) if r.get('temps_h') else '–'


def page_de(doc, r):
    for slug, cercles, _ in PAGES:
        if r['cercle'] in cercles:
            return slug


def entete(titre, description, label, ordre):
    # tableOfContents: false + bloc fc-rangs : pages élargies pour les tableaux (src/styles/fritecraft.css)
    return ['---', f'title: "{titre}"', f'description: "{description}"', 'tableOfContents: false', 'sidebar:',
            f'  label: "{label}"', f'  order: {ordre}', '---', '',
            '<!-- Page générée par generators/gen_rangs.py depuis code/rangs/rangs.yml : ne pas modifier à la main. -->',
            '<div class="fc-rangs"></div>', '']


def presentation(doc, L):
    rangs = doc['rangs']
    out = entete("Les rangs", "Les 27 rangs des joueurs de Fritecraft : comment monter, ce qu'il faut offrir, ce que l'on gagne.",
                 "Présentation", 0)
    out += [
        "Sur Fritecraft, votre progression est reconnue par un <b>rang</b>, inspiré de la hiérarchie religieuse "
        "qui entoure les divinités. Il y a <b>27 rangs</b>, répartis en cinq cercles et un sommet.",
        "",
        "Un rang ne vous rend pas plus fort au combat : il apporte du <b>confort</b> (homes, commandes pratiques), "
        "des <b>accès</b> (mondes de ressources, boutiques) et du <b>prestige</b> (titre, couleurs, apparences).",
        "",
        "## Les cercles", "",
        "| Cercle | Rangs | En bref |", "| --- | --- | --- |",
    ]
    for slug, cercles, intro in PAGES:
        noms = [r['nom'] for r in rangs if r['cercle'] in cercles]
        titre = doc['cercles'][cercles[0]]['nom']
        bref = intro.split('. ')[0].replace('<b>', '').replace('</b>', '').rstrip('.') + '.'
        out.append(f"| [{titre}](/rangs/{slug}/) | {', '.join(noms)} | {bref} |")
    out += [
        "", "## Comment monter de rang", "",
        "Chaque rang demande de réunir plusieurs conditions :", "",
        "- un <b>niveau total de talents</b> : la somme des niveaux de tous vos [talents](/talents/) ;",
        "- un <b>temps de jeu</b> minimum ;",
        "- à partir du Moine, une <b>adoration</b> arrivée à un certain niveau (n'importe laquelle des neuf : "
        "suivez votre divinité préférée) ; à partir du Diacre, s'ajoute un <b>total</b> pour les neuf adorations "
        "réunies (voir [Adorations](/fritecraft/adorations/)) ;",
        "- un <b>exploit</b> propre au rang (parcourir le monde, pêcher, vaincre un boss…) ;",
        "- une <b>offrande</b> : des émeraudes, de la <b>faveur divine</b> (des points d'expérience) et des objets.",
        "",
        "Dès que tout est réuni, le serveur vous propose le rang suivant : il suffit de <b>confirmer</b>. "
        "L'offrande est alors retirée : les émeraudes de votre compte, les points d'expérience et les objets de "
        "votre inventaire.",
        "",
        ":::tip[Bon à savoir]",
        "- Les objets de l'offrande doivent être <b>dans votre inventaire</b>, pas rangés dans un coffre ou une boîte.",
        "- L'expérience se perd en mourant : pensez à monter de rang avant de partir à l'aventure.",
        "- À partir du Moine, chaque montée de rang est annoncée à tout le serveur.",
        ":::",
        "",
        "## Commandes utiles", "",
        "| Commande | À quoi elle sert |", "| --- | --- |",
        "| `/rankinfo` | Votre rang actuel et ce qu'il vous manque pour le suivant |",
        "| `/rankinfo <rang>` | Les conditions d'un rang précis, par exemple `/rankinfo moine` |",
        "| `/ranklist` | La liste de tous les rangs |",
        "| `/rankup` | Monter de rang quand tout est prêt |",
        "| `/playtime` | Votre temps de jeu |",
        "| `/mcstats` | Vos niveaux de talents et leur total |",
        "| `/devotion` | Votre dévotion pour les neuf divinités |",
        "| `/balance` | Les émeraudes de votre compte |",
        "",
        "Dans les commandes, le nom du rang s'écrit sans accent : `pelerin`, `abbe`, `eveque`, `apotre`…",
        "",
        "## Tous les rangs", "",
        "Le détail des offrandes et des avantages se trouve dans la page de chaque cercle.", "",
        "| # | Rang | Talents | Temps de jeu | Adorations | Émeraudes | Faveur (XP) |",
        "| --- | --- | ---: | ---: | --- | ---: | ---: |",
    ]
    for i, r in enumerate(rangs, 1):
        lien = f"[{r['nom']}](/rangs/{page_de(doc, r)}/#{r['id']})"
        out.append(f"| {i} | {lien} | {nombre(r['power']) if r.get('power') else '–'} | {temps(r)} | "
                   f"{adorations(r)} | {nombre(r['emeraudes']) if r.get('emeraudes') else '–'} | "
                   f"{nombre(r['xp']) if r.get('xp') else '–'} |")
    return '\n'.join(out) + '\n'


def page_cercle(doc, L, ordre, slug, cercles, intro):
    tous = doc['rangs']
    rangs = [r for r in tous if r['cercle'] in cercles]
    pos, compteur = {}, {}
    for r in tous:
        compteur[r['cercle']] = compteur.get(r['cercle'], 0) + 1
        pos[r['id']] = compteur[r['cercle']]
    titre = doc['cercles'][cercles[0]]['nom']
    out = entete(titre, f"Les rangs du cercle {titre} : conditions, offrandes et avantages.", titre, ordre)
    out += [intro, "", "## Les rangs", ""]
    for r in rangs:
        out.append(f"- <a id=\"{r['id']}\"></a><b>{tous.index(r) + 1}. {r['nom']}</b> : {r['recit']}")

    entete_t = "| | " + " | ".join(f"<b>{r['nom']}</b>" for r in rangs) + " |"
    sep = "| --- | " + " | ".join(":---:" for _ in rangs) + " |"

    def ligne(titre, valeurs):
        return f"| {titre} | " + " | ".join(valeurs) + " |"

    out += ["", "## Conditions", "", entete_t, sep]
    out.append(ligne("<b>Talents</b><br><small>niveau total</small>",
                     [nombre(r['power']) if r.get('power') else '–' for r in rangs]))
    out.append(ligne("<b>Temps de jeu</b>", [temps(r) for r in rangs]))
    if any(r.get('adoration_meilleure') for r in rangs):
        out.append(ligne("<b>Adoration</b><br><small>la meilleure des neuf</small>",
                         [f"niveau {r['adoration_meilleure']}" if r.get('adoration_meilleure') else '–' for r in rangs]))
    if any(r.get('adoration_total') for r in rangs):
        out.append(ligne("<b>Adorations</b><br><small>total des neuf</small>",
                         [str(r['adoration_total']) if r.get('adoration_total') else '–' for r in rangs]))
    if any(r.get('stats') or r.get('tutoriel') for r in rangs):
        out.append(ligne("<b>Exploit</b>", [exploit(r) for r in rangs]))
    out.append(ligne("<b>Émeraudes</b>", [nombre(r['emeraudes']) if r.get('emeraudes') else '–' for r in rangs]))
    out.append(ligne("<b>Faveur</b><br><small>points d'expérience</small>",
                     [nombre(r['xp']) if r.get('xp') else '–' for r in rangs]))

    # Offrandes : une colonne par rang
    out += ["", "## Offrandes", ""]
    avec_div = any('offrande_divinites' in doc['cercles'][c] or 'offrande_divinites_de' in doc['cercles'][c]
                   for c in cercles)
    if not avec_div:
        out += ["Les objets à apporter pour chaque rang : chaque case montre l'objet et la quantité.", "", entete_t, sep]
        idents = []
        for r in rangs:
            for o in r.get('objets') or []:
                if o['objet'] not in idents:
                    idents.append(o['objet'])
        for ident in idents:
            cells = []
            for r in rangs:
                q = sum(o['quantite'] for o in r.get('objets') or [] if o['objet'] == ident)
                cells.append(case(L, doc, ident, q) if q else "–")
            out.append(ligne(nom(L, doc, ident), cells))
    else:
        out += ["Chaque rang demande une offrande pour le <b>Clergé</b> (première ligne), plus un objet pour chacune "
                "des neuf divinités. Chaque case montre l'objet et la quantité à apporter (le nom apparaît au survol) : "
                "les quantités augmentent à chaque rang du cercle.", "", entete_t, sep]
        sym = []
        for r in rangs:
            o = (r.get('objets') or [{}])[0]
            sym.append(case(L, doc, o['objet'], o['quantite']) if o else '–')
        out.append(ligne("Pour le Clergé", sym))
        for cle, nom_div in DIVINITES:
            cells, ident = [], None
            for r in rangs:
                lst = rg.offrandes_divinites(doc, r, pos[r['id']])
                table_cercle = doc['cercles'][r['cercle']]
                table = (doc['cercles'][table_cercle['offrande_divinites_de']] if 'offrande_divinites_de' in table_cercle
                         else table_cercle)['offrande_divinites']
                ident = table[cle]['objet']
                cells.append(case(L, doc, ident, dict(lst).get(ident)))
            titre = f"{nom(L, doc, ident)}<br><small>pour [{nom_div}](/adorations/{nom_div.lower()}/)</small>"
            out.append(ligne(titre, cells))
        if any(o['objet'].startswith('fritecraft:') for r in rangs for o in r.get('objets') or []):
            out += ["", ":::note", "Le cœur et les objets de rareté Légendaire sont des objets propres à Fritecraft : "
                    "voir la page [Raretés](/packs/raretes/).", ":::"]

    out += ["", "## Ce que chaque rang débloque", "",
            "Les avantages s'ajoutent : un rang garde tout ce que donnaient les rangs précédents.", ""]
    for r in rangs:
        texte = (r.get('apports') or {}).get('texte', '–')
        # Bonus de plafond de vente : prévu dans rangs.yml mais pas encore donné en jeu, donc pas annoncé sur le wiki
        # (24/12/2026). Retirer ces deux lignes quand les rangs donneront friteshop.plafond.<n>.
        texte = re.sub(r'(, )?plafond de vente en boutique \+\d+ %', '', texte, flags=re.I).strip(' ,')
        texte = '–' if texte in ('', '.') else texte
        out.append(f"- <b>{r['nom']}</b> : {texte}")
    return '\n'.join(out) + '\n'


def main():
    doc = yaml.safe_load((CODE / 'rangs.yml').read_text(encoding='utf-8'))
    L = ga.lang()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'presentation.md').write_text(presentation(doc, L), encoding='utf-8')
    for i, (slug, cercles, intro) in enumerate(PAGES, 1):
        (OUT / f'{slug}.md').write_text(page_cercle(doc, L, i, slug, cercles, intro), encoding='utf-8')
    if ga.manquants or ga.manquants_icones:
        print('Noms manquants :', sorted(ga.manquants), '| icônes manquantes :', sorted(ga.manquants_icones))
    print('Pages écrites :', 1 + len(PAGES))


if __name__ == '__main__':
    main()
