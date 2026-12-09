---
title: "Les coulisses du serveur"
description: "Comment fonctionne Fritecraft, côté machine : mondes séparés, cache en mémoire vive, sauvegardes, surveillance, serveur de test."
sidebar:
  label: "Les coulisses"
---

<!-- Page écrite à la main. Version volontairement courte : aucun détail technique exploitable (versions, adresses, ports, outils de sauvegarde ou de supervision). Le détail est dans Notion (page « Architecture cible », avec l'archive de l'ancienne page Infrastructure). -->

Pour les curieux, voici en quelques mots ce qui fait tourner Fritecraft.

## Une machine dédiée

<figure class="fc-illustration"><img src="/pages/coulisses/serveur.png?v=92371654" alt="Dessin en pixels du serveur de baie, façade avec vingt-quatre baies de disques verticales" width="650" height="180"><figcaption>Serveur Fritecraft PowerEdge R730XD</figcaption></figure>

Fritecraft ne tourne pas sur une offre de location partagée : le serveur dispose de sa **propre machine**, un serveur d'entreprise géré par l'équipe :

- **Modèle** : Dell PowerEdge R730xd, serveur de baie ;
- **Processeurs** : 2 Intel Xeon, 12 cœurs et 24 fils d'exécution au total ;
- **Mémoire vive** : 256 Go, dont une grande partie sert de cache aux disques (voir plus bas) ;
- **Stockage** : 23 disques de 2 To (environ 42 To), qui supportent la panne de deux disques à la fois sans perte, et un SSD pour le système et les bases de données.

## Des mondes séparés

Chaque monde ([Bouquenia, Survie, Ressources](/fritecraft/serveurs/)) tourne **à part**. Un relais les réunit : vous vous connectez à une seule adresse, et vous passez d'un monde à l'autre sans vous en rendre compte. Ainsi, un monde très chargé ne ralentit pas les autres, et un monde peut être mis à jour sans fermer tout le serveur.

## Un cache en mémoire vive

Les mondes sont conservés sur les disques, dans un système de fichiers moderne, **ZFS**. Il a un atout pour un serveur de jeu : son **cache ARC**, qui garde en **mémoire vive** tout ce qui est lu souvent.

- La première fois qu'une partie d'un monde est lue, elle vient des disques. Ensuite, elle reste en mémoire : les lectures suivantes sont **bien plus rapides**, car la mémoire vive est sans comparaison plus rapide qu'un disque.
- Le cache s'adapte tout seul : il garde ce qui sert le plus, et rend de la mémoire aux mondes quand ils en ont besoin.
- Rien n'est jamais *uniquement* en mémoire : tout ce qui est écrit est enregistré sur les disques en quelques secondes. En cas de coupure brutale, on ne perd au plus que ces quelques secondes, et les fichiers restent intacts.
- ZFS vérifie aussi l'intégrité de chaque donnée et les compresse, ce qui économise de la place sans ralentir le jeu.

## Sauvegardes

Tout est **sauvegardé automatiquement, chaque nuit**, avec une copie sur une autre machine : même en cas de panne grave du serveur, rien n'est perdu. L'historique est conservé plusieurs mois. Et à Fritecraft, rien n'est jamais supprimé : les mondes et les données depuis 2012 sont toujours archivés (voir l'[histoire du serveur](/fritecraft/histoire/)).

## Une surveillance permanente

Le serveur et ses services sont **surveillés en continu**, et l'équipe est prévenue en cas de problème. Une [page publique d'état des services](https://health.fritecraft.fr/) montre à tout moment si le serveur, le site et le wiki sont en ligne.

## Un serveur de test

Chaque nouveauté (mise à jour de Minecraft, nouvelle fonctionnalité, réglage) est d'abord essayée sur un **serveur de test**, fermé au public, avant d'arriver en jeu.

## Des outils faits pour Fritecraft

Beaucoup de fonctionnalités reposent sur des outils **écrits pour Fritecraft** : boutiques, objets, quêtes et collections, jusqu'aux messages des divinités sur le Discord. Le serveur ne dépend plus de modules abandonnés par leurs auteurs, et peut suivre les nouvelles versions de Minecraft.

## Le wiki

Ce wiki est hébergé **à part du serveur de jeu** : il reste accessible même pendant une maintenance.
