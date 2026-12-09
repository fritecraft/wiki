---
title: "Modération"
description: "Les commandes à la disposition des modérateurs : sanctions, historique, signalements, enquêtes sur les blocs et le tchat."
---

Commandes utiles aux modérateurs, et la façon de s'en servir. Les sanctions suivent le [règlement](/fritecraft/reglement/) : elles sont graduées, une sanction vaut pour le jeu **et** le Discord, et on ne les discute pas en public.

:::note
Page préparée avant l'ouverture : ces outils sont en cours d'essai et certaines commandes peuvent encore changer. Les droits ci-dessous sont ceux du groupe Modérateur ; l'Admin en a davantage et peut ajuster cette répartition.
:::

## Avant de sanctionner

- **Toujours un motif clair.** Il est affiché au joueur et conservé dans son historique : écrivez-le comme si le joueur allait le relire (c'est le cas).
- **Graduez** : rappel à l'ordre, avertissement, mise en sourdine, exclusion temporaire, bannissement définitif. Les fautes graves (triche, propos haineux, menaces, contenu illégal) peuvent aller directement au bannissement.
- **Vérifiez l'historique du joueur** avant d'agir : `/bminfo <pseudo>`.
- **Un doute ?** Laissez une note (`/addnote`) et demandez à un autre membre du staff. Pour contester une sanction, un joueur s'adresse à un autre membre du staff que celui qui l'a donnée.
- **Les modérateurs ne peuvent pas se sanctionner entre eux.** Un problème avec un collègue se règle avec un admin.
- Le tchat, les commandes et l'historique des joueurs servent à **modérer**, pas à satisfaire sa curiosité : n'en parlez pas en dehors du staff.

## Sanctions

Le pseudo peut être celui d'un joueur **hors ligne**. Les durées s'écrivent collées, par exemple `30m`, `2h`, `7d`, `1w`, `1mo` ou `1w2d` (m = minutes, h = heures, d = jours, w = semaines, mo = mois).

- `/warn <pseudo> <motif>` : avertissement, affiché au joueur et gardé dans son historique
- `/tempwarn <pseudo> <durée> <motif>` : avertissement qui expire au bout d'un certain temps
- `/dwarn <pseudo>` : supprime son dernier avertissement
- `/mute <pseudo> <motif>` : mise en sourdine définitive (plus de tchat)
- `/tempmute <pseudo> <durée> <motif>` : mise en sourdine temporaire
- `/unmute <pseudo> [motif]` : rend la parole
- `/kick <pseudo> <motif>` : exclut le joueur connecté (il peut revenir)
- `/tempban <pseudo> <durée> <motif>` : bannissement temporaire
- `/ban <pseudo> <motif>` : bannissement définitif
- `/unban <pseudo> [motif]` : lève un bannissement

Un joueur banni voit le motif et la durée restante à sa prochaine connexion, avec un code pour **faire appel** depuis la page de gestion du staff. Les autres membres du staff connectés sont prévenus de chaque sanction.

## Historique et suivi

- `/bminfo <pseudo>` : fiche du joueur : bans, mutes, expulsions, avertissements, notes, sanction en cours
- `/bmnames <pseudo>` : anciens pseudos du joueur
- `/addnote <pseudo> <message>` : ajoute une note privée, visible du staff seulement
- `/notes <pseudo>` : lit les notes d'un joueur
- `/banlist` : liste des joueurs bannis
- `/reasons` : motifs prédéfinis, pour gagner du temps

## Signalements

Tout joueur peut signaler quelqu'un avec `/report <pseudo> <motif>`. Le staff est prévenu, et le signalement garde l'endroit où il a été fait ainsi qu'un extrait de l'activité du serveur à ce moment.

- `/reports list` : liste des signalements ouverts
- `/reports assign <numéro>` : prend un signalement en charge (ou l'assigne à un collègue)
- `/reports unassign <numéro>` : le remet dans la liste
- `/reports tp <numéro>` : se téléporte à l'endroit du signalement
- `/reports close <numéro> <commentaire>` : clôture avec un commentaire

## Enquêter sur les blocs, le tchat et les commandes

Le serveur garde en mémoire ce que font les joueurs : blocs posés ou cassés, coffres ouverts, objets pris ou déposés, tchat, commandes, connexions.

- `/co inspect` : active ou coupe l'inspecteur : clic sur un bloc pour voir qui l'a posé ou cassé, clic droit sur un coffre pour voir qui l'a ouvert
- `/co near` : ce qui s'est passé dans un rayon de 5 blocs autour de vous
- `/co lookup <filtres>` : recherche avancée (ci-dessous)
- `/co lookup <page>` : affiche une autre page de résultats

Filtres de recherche, à combiner :

- `user:` : le joueur (exemple : `user:Pseudo`)
- `time:` : depuis combien de temps (exemples : `time:2h`, `time:3d`)
- `radius:` : autour de vous (exemple : `radius:20`)
- `action:` : le type d'action (exemples : `action:chat`, `action:command`, `action:session`, `action:container`, `action:block`)
- `include:` / `exclude:` : seulement ou sans certains blocs ou objets (exemple : `include:diamond_ore`)

Exemples :

- Ce qu'un joueur a écrit : `/co lookup user:Pseudo time:1d action:chat`
- Les commandes qu'il a tapées : `/co lookup user:Pseudo time:1d action:command`
- Ce qui a disparu d'un coffre : `/co lookup radius:5 time:3d action:container`
- Ses connexions : `/co lookup user:Pseudo time:7d action:session`

Seul un admin peut **annuler** ou **rétablir** des blocs (`/co rollback`, `/co restore`) : en cas de grief, notez qui, quand et où, et prévenez un admin.

## Statistiques

- `/plan inspect <pseudo>` : résumé de l'activité d'un joueur (temps de jeu, dernières connexions)
- `/plan player <pseudo>` : lien vers sa page d'analyse détaillée
- `/plan search <texte>` : cherche un joueur
- `/plan server` : lien vers la page du serveur

## Réservé aux admins

Bannissements par adresse IP et de plages d'adresses, interdiction de pseudos, exclusion de tous les joueurs, suppression d'historique, retour en arrière des blocs. Demandez à un admin si une situation l'exige.
