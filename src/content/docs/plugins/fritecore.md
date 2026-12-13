---
title: "fritecore"
description: "fritecore réunit les petites fonctionnalités de Fritecraft : menus, paramètres, tableau de scores, Coffre du Néant, parchemins et grimoires, spawners scellés, pénalité de mort, accueil et mini-jeux."
sidebar:
  order: 1
---

<!-- Page écrite à la main (12/12/2026). Source : code/fritecore (README, config.yml, objets.yml). Pas de prix tant qu'ils ne sont pas validés. -->

<img src="/pages/plugins/ender_eye.png" alt="Œil de l'Ender" width="64" height="64" style="float: right; margin-left: 1rem;">

**fritecore** réunit les **petites fonctionnalités** du serveur : chacune est un « module » que le serveur allume ou éteint selon le monde. Voici ce qu'elles changent pour vous.

## Les menus

La commande **`/menu`** ouvre le **menu du serveur** : votre fiche (rang, émeraudes en banque, niveau de puissance, temps de jeu) et des raccourcis vers tout le reste. Le détail est sur la page [Menu](/tutoriels/menu/).

| Commande | Menu |
| --- | --- |
| `/menu` | le menu principal |
| `/talents` | vos talents, niveau et progression |
| `/adorations` | les neuf divinités et votre dévotion |
| `/warps` | les stations de Bouquenia |
| `/serveurs` | changer de monde sur le réseau |
| `/utilitaires` | les outils pratiques débloqués |
| `/parametres` | vos paramètres |

## Vos paramètres

Le bouton **Paramètres** du menu (ou **`/parametres`**) ouvre un écran d'interrupteurs : un clic active ou désactive. Vos choix vous suivent sur tous les serveurs.

- **Le tableau de scores**, à droite de l'écran : l'afficher ou non, et choisir ses lignes (rang, émeraudes en banque, niveau de puissance des talents, niveaux d'adoration, temps de jeu).
- **Le tchat** : recevoir ou non les messages privés, le son des messages privés, le son quand on écrit votre pseudo, les demandes de téléportation et les messages de mort des autres joueurs.
- **Les talents** : les messages des compétences dans le tchat, le son de montée de niveau, et la préparation des compétences d'un clic droit avec l'outil.

## Le Coffre du Néant

Sur Fritecraft, le coffre de l'Ender devient le **Coffre du Néant** : un seul coffre personnel, le même dans tous les mondes. Il commence avec **une rangée** et s'agrandit **rangée par rangée** jusqu'à six, en lisant les **grimoires du Néant** (II à VI), chacun plus cher que le précédent. Les objets d'une rangée retirée ne sont jamais perdus : ils réapparaissent quand le coffre retrouve sa taille.

Un bloc de coffre de l'Ender ouvre votre Coffre du Néant. Pour l'ouvrir **de n'importe où** avec **`/ec`**, il faut lire le **Grimoire de l'Appel du Néant** (ou atteindre le rang de Vicaire).

## Parchemins et grimoires

Certains objets s'**utilisent d'un clic droit** : ils se consomment et produisent un effet. On les trouve à la boutique [Parchemins et grimoires](/boutiques/parchemins/).

- **Grimoires** : ils enseignent un savoir pour toujours, par exemple briser le sceau des spawners (voir [Spawners et grimoires](/aventures/spawners/)) ou agrandir le Coffre du Néant. Un savoir déjà connu ne consomme pas le grimoire.
- **Parchemins de biome** : une traînée de particules montre la **direction** du biome cherché (forêts, jungles, plaines, terres arides, neiges, ou contrées rares). Ils ne téléportent pas. Si vous êtes déjà dans ce biome, ou s'il n'y en a pas assez près, le parchemin n'est pas consommé.
- **Parchemin d'errance** : il vous emmène au hasard, loin du point d'apparition, dans un monde d'exploration.
- **Parchemins de prospection** (trois tailles) : ils comptent ce qui se cache autour de vous : gisements de minerais précieux, générateurs de créatures, coffres pas encore ouverts et la rareté de leur contenu. Ils ne donnent **jamais de coordonnées**.
- **Parchemin des âmes** : il signale un spawner proche et sa direction.
- **Bénédiction Divine** : elle annule la pénalité de votre prochaine mort.

Ces objets ne fonctionnent que dans les mondes prévus pour eux ; ailleurs, ils sont refusés sans être consommés.

## Les spawners scellés

Hollowgirl scelle les **spawners** et les **trial spawners** : sans le savoir nécessaire, on ne peut pas les casser. Avec lui, on récupère un spawner **neutre**, qui ne fait plus apparaître de créatures. Tout est expliqué sur [Spawners et grimoires](/aventures/spawners/).

## La mort

Dans les mondes Survie et Ressources, vous **gardez votre inventaire** en mourant, mais Hollowgirl prend sa part : de l'expérience, un peu de progression dans vos talents et vos adorations, et une partie de vos ressources, qui restent au sol quelque temps. Les nouveaux venus sont épargnés. Détails : [La mort](/aventures/mort/).

## L'accueil

À votre toute première connexion, le [règlement](/fritecraft/reglement/) s'affiche dans le tchat. Vous pouvez le relire à tout moment avec **`/rules`**.

## Les mini-jeux

Sur le monde des mini-jeux, chaque partie se joue avec un **inventaire à part** : vos affaires sont mises à l'abri au début de la partie et vous sont rendues à la fin, même si vous vous déconnectez en cours de route.
