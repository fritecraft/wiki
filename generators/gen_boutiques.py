#!/usr/bin/env python3
"""Génère la section « Boutiques » du wiki : une page de présentation et un tableau des prix par boutique.

Usage :  python3 generators/gen_boutiques.py [chemin/vers/boutiques]

Source : les fichiers de boutique de friteshop (le plugin de boutiques de Fritecraft), qui font foi pour les prix :
fritecraft_2027/volumes/friteshop/<instance>/boutiques/ (par défaut l'instance « test »). Une boutique = un fichier
<id>.yml (titre, description, produits) ; tous les prix, lots, stocks et limites sont dans prix.yml.
Les prix publiés sont les prix de RÉFÉRENCE (stock à sa valeur de base) : en jeu, ils varient avec le stock.
Noms français et icônes : mêmes fonctions que la section Adorations (gen_adorations.py : fichier de langue du jeu 26.3,
rendus d'inventaire mc.nerothe.com sinon textures du client), icônes dans public/boutiques/icones/ (commitées).
Objets Fritecraft (fritecraft:…) : noms et icônes de la page Spawners (public/pages/spawners/).
Les pages générées sont commitées ; ne PAS les éditer à la main. Relancer après chaque changement des boutiques.
"""
import re, shutil, sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_adorations as ga  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / 'fritecraft_2027/volumes/friteshop/test/boutiques'
OUT = ROOT / 'src/content/docs/boutiques'

# Objets Fritecraft : nom affiché et icône (page Spawners)
FRITECRAFT = {
    'parchemin_ames': ('Parchemin des âmes', '/pages/spawners/parchemin_ames.png'),
    'grimoire_cages': ('Grimoire des cages', '/pages/spawners/grimoire_cages.png'),
    'grimoire_funeste': ('Grimoire funeste', '/pages/spawners/grimoire_funeste.png'),
}
SANS_NIVEAU = {'silk_touch', 'aqua_affinity', 'flame', 'infinity', 'multishot', 'channeling'}   # un seul niveau dans le jeu
NOMS = {'potion/water': "Fiole d'eau"}
# Cuivre oxydé ou ciré : racheté au même prix que la version neuve, donc pas répété dans la page des objets rachetés.
PATINE = re.compile(r'^minecraft:(waxed_)?(exposed_|weathered_|oxidized_)?(?<=_)\w*(copper|lightning_rod)\w*$')
# Objets Fritecraft rencontrés mais absents de FRITECRAFT : ignorés, listés à la fin.
ignores = set()


def texte(s):
    """Retire les balises MiniMessage (<gray>, <#E0B000>, <b>…)."""
    return re.sub(r'<[^>]+>', '', s or '').strip()


def montant(s):
    """'2666' -> '2 666' ; '0,5' -> '0,5' (prix d'un lot, en émeraudes)."""
    if s is None:
        return '—'
    v = float(str(s).replace(',', '.'))
    e, d = f'{v:.2f}'.split('.')
    e = f'{int(e):,}'.replace(',', ' ')
    d = d.rstrip('0')
    return e + (',' + d if d else '')


def objet(L, ident):
    """(nom, chemin de l'icône ou None) d'un identifiant minecraft:… ou fritecraft:…"""
    ns, _, cle = ident.partition(':')
    if ns == 'fritecraft':
        if cle not in FRITECRAFT:
            ignores.add(ident)  # objet pas encore documenté sur le wiki : ignoré (compléter FRITECRAFT pour le publier)
            return None, None
        return FRITECRAFT[cle]
    if cle.startswith('enchanted_book/'):   # un livre = un enchantement à un niveau
        ench, _, niveau = cle.split('/')[1].rpartition('_')
        seul = ench in SANS_NIVEAU
        return f"Livre {L[f'enchantment.minecraft.{ench}']}" + ('' if seul else ' ' + ga.roman(L, int(niveau))), ga.icone('enchanted_book')
    if cle in NOMS:
        return NOMS[cle], ga.icone(cle.split('/')[0])
    return ga.nom_objet(L, cle), ga.icone(cle)


def img(src, taille=32):
    return f'<img class="shop-ico" src="{src}" alt="" width="{taille}" height="{taille}" loading="lazy">' if src else ''


def main():
    if not (SRC / 'prix.yml').is_file():
        sys.exit(f'Boutiques introuvables : {SRC}')
    L = ga.lang()
    P = yaml.safe_load((SRC / 'prix.yml').read_text(encoding='utf-8'))
    prix = {p['objet']: p for p in P['prix']}
    cat_nom = {k: v['nom'] for k, v in P.get('categories', {}).items()}

    boutiques = []
    for f in sorted(SRC.glob('*.yml')):
        if f.name in ('prix.yml', 'materiaux.yml', 'fenetre-stocks.yml'):
            continue  # prix, stock par matériaux et fenêtre des stocks : pas des boutiques
        d = yaml.safe_load(f.read_text(encoding='utf-8'))
        if d.get('reservee-au-pnj') in (True, 'oui'):
            continue  # ouverte seulement par un PNJ : absente de /shop, donc du wiki
        boutiques.append((d.get('case-menu-principal', 999), f.stem, d))
    boutiques.sort()

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    index = []
    for ordre, (_, bid, d) in enumerate(boutiques, start=1):
        titre = texte(d['titre'])
        titre_page = f'Boutique de {titre}' if titre.endswith('girl') else f'Boutique {titre}'
        desc = ' '.join(texte(x) for x in d.get('description', []))
        lignes = []
        for p in sorted(d.get('produits', {}).values(), key=lambda p: p.get('case', 0)):
            pr = prix.get(p['objet'])
            if pr is None:
                sys.exit(f'{bid} : {p["objet"]} absent de prix.yml')
            nom, ico = objet(L, p['objet'])
            if nom is None:
                continue
            lot = pr.get('lot', 1)
            if lot > 1:
                nom += f' (lot de {lot})'
            notes = []
            if pr.get('rare'):
                notes.append('Butin rare')
            if 'categorie' in pr:
                c = pr['categorie']
                notes.append(f'Limite du jour : {cat_nom.get(c, c)}')
            if 'debloque-par' in p:
                notes.append('Débloqué par : ' + p['debloque-par'])
            if pr.get('dynamique') in (False, 'non'):
                notes.append('Prix fixe')
            lignes.append((nom, montant(pr.get('achat')), montant(pr.get('vente')), ico, ' ; '.join(notes)))
        lignes.sort(key=lambda x: ga.tri_cle(x[0]) if hasattr(ga, 'tri_cle') else x[0].lower())
        avec_notes = any(x[4] for x in lignes)
        tete = '| Objet | Achat | Vente |' + (' Remarques |' if avec_notes else '')
        sep = '| --- | ---: | ---: |' + (' --- |' if avec_notes else '')
        corps = [f'| {img(ico)} {n} | {a} | {v} |' + (f' {r} |' if avec_notes else '') for n, a, v, ico, r in lignes]
        icone_b = ga.icone(d['icone'].split(':', 1)[1]) if d.get('icone') else None
        (OUT / f'{bid}.md').write_text(f'''---
title: "{titre_page}"
description: "{desc}"
sidebar:
  label: "{titre}"
  order: {ordre}
---

<!-- Page générée par generators/gen_boutiques.py depuis les fichiers de boutique : ne pas modifier à la main. -->

{desc} **{len(lignes)} objets.**

Prix de référence en émeraudes, pour un objet ou pour le lot indiqué. En jeu, les prix montent quand le stock baisse et descendent quand il monte : voir la [présentation des boutiques](/boutiques/). Un tiret (—) indique que l'opération est impossible.

{tete}
{sep}
{chr(10).join(corps)}
''', encoding='utf-8')
        index.append((bid, titre, desc, len(lignes), icone_b))
        print(f'{titre} : {len(lignes)} objets')

    # Vente seule : objets de prix.yml placés dans aucune boutique, avec un prix de vente et sans prix d'achat.
    places = {p['objet'] for _, _, d in boutiques for p in d.get('produits', {}).values()}
    revente = []
    variantes = 0
    for ident, pr in prix.items():
        if ident in places or 'achat' in pr or 'vente' not in pr:
            continue
        if PATINE.match(ident):
            variantes += 1
            continue
        nom, ico = objet(L, ident)
        if nom is None:
            continue
        lot = pr.get('lot', 1)
        if lot > 1:
            nom += f' (lot de {lot})'
        revente.append((nom, montant(pr.get('vente')), ico))
    revente.sort(key=lambda x: ga.tri_cle(x[0]) if hasattr(ga, 'tri_cle') else x[0].lower())
    note_cuivre = ('\n\nLes blocs de cuivre et leurs dérivés se vendent aussi **oxydés ou cirés**, au même prix que la version '
                   'neuve.' if variantes else '')
    if revente:
        corps = '\n'.join(f'| {img(ico)} {n} | {v} |' for n, v, ico in revente)
        (OUT / 'revente.md').write_text(f'''---
title: "Objets rachetés"
description: "Objets que les boutiques rachètent sans les proposer à l'achat."
sidebar:
  label: "Objets rachetés"
  order: {len(boutiques) + 1}
---

<!-- Page générée par generators/gen_boutiques.py depuis les fichiers de boutique : ne pas modifier à la main. -->

Ces objets n'apparaissent dans aucune boutique et ne s'achètent pas, mais les boutiques les rachètent. Pour les vendre, utilisez <code>/sell</code>, <code>/sellall</code> ou <code>/sellhand</code>. **{len(revente)} objets.**

Prix de vente de référence en émeraudes, pour un objet ou pour le lot indiqué.{note_cuivre}

| Objet | Vente |
| --- | ---: |
{corps}
''', encoding='utf-8')
        print(f'Objets rachetés : {len(revente)}')

    tab = '\n'.join(f'| {img(ico)} [{t}](/boutiques/{b}/) | {de} | {n} |' for b, t, de, n, ico in index)
    total = sum(x[3] for x in index)
    lien_revente = ('\n\nCertains objets courants (fleurs, petites plantes…) ne sont proposés dans aucune boutique mais se '
                    'revendent quand même avec ces commandes : voir les [objets rachetés](/boutiques/revente/).'
                    if revente else '')
    (OUT / 'index.md').write_text(f'''---
title: "Boutiques"
description: "Les boutiques de Fritecraft : fonctionnement, prix, stocks et limites de vente."
sidebar:
  label: "Présentation"
  order: 0
---

<!-- Page générée par generators/gen_boutiques.py depuis les fichiers de boutique : ne pas modifier à la main. -->

Les boutiques permettent d'acheter des ressources et de vendre vos butins contre des émeraudes, la monnaie de Fritecraft. Elles sont rangées par affinité : une boutique par divinité, et quelques boutiques pratiques (redstone, construction, décoration…). **{len(index)} boutiques, {total} objets.**

| Boutique | Contenu | Objets |
| --- | --- | ---: |
{tab}

## Acheter et vendre

Ouvrez le menu des boutiques avec <code>/shop</code> (ou <code>/boutique</code>), puis choisissez une boutique. Dans une boutique :

- **clic gauche** : acheter un lot ; **Maj + clic gauche** : acheter une pile ;
- **clic droit** : vendre un lot ; **Maj + clic droit** : vendre tout cet objet.

Pour vendre sans passer par les menus :

| Commande | Effet |
| --- | --- |
| <code>/sell</code> | Ouvre le menu de vente : déposez-y les objets, puis vendez (ou fermez le menu). Il s'ouvre aussi depuis <code>/shop</code>, par l'entonnoir. |
| <code>/sellall</code> | Vend tout ce qui peut l'être dans votre inventaire (l'armure portée et la seconde main ne sont pas vendues). |
| <code>/sellhand</code> | Vend la pile que vous tenez en main. |
| <code>/plafond</code> | Affiche vos ventes du jour et ce qu'il vous reste à vendre. |

Hors des menus, chaque objet est vendu à la boutique qui le paie le mieux. Seuls les objets « neufs » se vendent : ni renommés, ni enchantés, ni abîmés. Les livres enchantés font exception s'ils ne portent qu'un seul enchantement, au niveau de la [boutique](/boutiques/livres/) ; ils se vendent un par un, et <code>/sellall</code> les laisse dans votre sac.{lien_revente}

## Des prix qui suivent le stock

Les stocks sont **communs à tous les joueurs** et à tous les mondes. Ce que les joueurs vendent remplit le stock, ce qu'ils achètent le vide, et il revient doucement vers sa valeur normale avec le temps.

Les objets fabriqués n'ont pas de stock à eux : ils utilisent celui de leurs **matériaux**. Une torche est faite de charbon et d'un peu de bois, un bloc d'or de neuf lingots d'or : acheter un bloc d'or retire neuf lingots du stock, en vendre un en rajoute neuf. La description de l'objet en jeu indique de quoi il est fait et le stock de chaque matériau. Les matériaux d'une même vente sont additionnés avant d'être rajoutés au stock : un bâton vendu seul ne suffit pas à rajouter une bûche, mais une pile entière, si.

Un objet fabriqué s'achète un peu plus cher que ses matériaux, et se revend ce que valent ses matériaux : fabriquer pour revendre ne rapporte donc rien de plus que vendre les matériaux eux-mêmes.

Le prix suit ce stock : au stock normal, l'objet est au **prix de référence** indiqué dans ce wiki. Quand le stock se vide, le prix monte, jusqu'au double ; quand il est bien rempli, il baisse, jusqu'à la moitié. Un objet fait de plusieurs matériaux suit surtout le stock de son matériau le plus précieux. Le prix du moment et sa tendance sont affichés dans la description de l'objet. Acheter pour revendre plus tard n'est donc pas une source de profit. Quelques objets ont un prix fixe.

Les **butins rares** (disques, têtes, butins de monstres rares…) ne se fabriquent pas : leur stock part de zéro, et on ne peut les acheter que si des joueurs en ont vendu.

## Limites de vente

- **Plafond du jour** : chaque joueur peut vendre pour un certain nombre d'émeraudes par jour, toutes boutiques confondues. Si une vente le dépasse, la partie qui passe est vendue et le reste vous est rendu.
- **Limites par catégorie** : les ressources faciles à produire en grande quantité (cultures, bois, pierre, butins des fermes à monstres…) ont en plus une limite de piles vendues par jour, commune à toute leur catégorie. Elle est indiquée dans la colonne « Remarques » des boutiques et dans la description de l'objet en jeu. Là aussi, le surplus vous est rendu. Après chaque vente, le chat récapitule ce qui a été vendu et pour combien.

- **Pour les artisans** : exercer un [métier](/metiers/) augmente la limite et le prix de vente des objets de ce métier.
- **Chez les villageois** : les émeraudes qu'ils vous donnent ne comptent pas dans ce plafond, mais elles ont leur propre limite, voir [Économie et banque](/fritecraft/economie/).

Le jour change à **4 h du matin** (heure de Paris) : plafond et limites repartent à zéro.
''', encoding='utf-8')
    if ignores:
        print('Objets Fritecraft ignorés (absents de FRITECRAFT) :', sorted(ignores))
    if ga.manquants:
        print('Noms manquants :', sorted(ga.manquants))
    if ga.manquants_icones:
        print('Icônes manquantes :', sorted(ga.manquants_icones))


if __name__ == '__main__':
    main()
