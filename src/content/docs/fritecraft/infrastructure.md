---
title: "Les coulisses du serveur"
description: "Comment fonctionne Fritecraft, côté machine : mondes séparés, mémoire vive, sauvegardes, serveur de test."
sidebar:
  label: "Les coulisses"
---

<!-- Page écrite à la main. Version volontairement courte : aucun détail technique exploitable (versions, adresses, ports, matériel, outils de sauvegarde ou de supervision). Le détail est dans Notion (page « Architecture cible », avec l'archive de l'ancienne page Infrastructure). -->

Pour les curieux, voici en quelques mots ce qui fait tourner Fritecraft.

## Une machine dédiée

<figure class="fc-illustration"><img src="/pages/coulisses/serveur.png?v=92371654" alt="Dessin en pixels du serveur de baie, façade avec vingt-quatre baies de disques verticales" width="650" height="180"><figcaption>Serveur Fritecraft PowerEdge R730XD</figcaption></figure>

Fritecraft ne tourne pas sur une offre de location partagée : le serveur dispose de sa **propre machine**, un serveur d'entreprise géré par l'équipe :

- **Modèle** : Dell PowerEdge R730xd, serveur de baie ;
- **Processeurs** : 2 Intel Xeon, 12 cœurs et 24 fils d'exécution au total ;
- **Mémoire vive** : 256 Go, dont une partie accueille les mondes (voir plus bas) ;
- **Stockage** : 24 disques de 2 To (environ 42 To), qui supportent la panne de deux disques à la fois sans perte, et un SSD pour les bases de données.

## Des mondes séparés

Chaque monde ([Bouquenia, Survie, Ressources](/fritecraft/serveurs/)) tourne **à part**. Un relais les réunit : vous vous connectez à une seule adresse, et vous passez d'un monde à l'autre sans vous en rendre compte. Ainsi, un monde très chargé ne ralentit pas les autres, et un monde peut être mis à jour sans fermer tout le serveur.

## Les mondes en mémoire vive

Les mondes sont chargés dans la **mémoire vive** de la machine plutôt que lus sur les disques. La différence est énorme : les accès y sont **environ mille fois plus rapides**. Les mondes sont recopiés très régulièrement sur les disques, pour que rien ne se perde.

## Sauvegardes

Tout est **sauvegardé automatiquement**, chaque jour, et avant chaque mise à jour. Et à Fritecraft, rien n'est jamais supprimé : les mondes et les données depuis 2012 sont toujours archivés (voir l'[histoire du serveur](/fritecraft/histoire/)).

## Un serveur de test

Chaque nouveauté (mise à jour de Minecraft, nouvelle fonctionnalité, réglage) est d'abord essayée sur un **serveur de test**, fermé au public, avant d'arriver en jeu.

## Des outils faits pour Fritecraft

Beaucoup de fonctionnalités reposent sur des outils **écrits pour Fritecraft** : boutiques, objets, quêtes et collections. Le serveur ne dépend plus de modules abandonnés par leurs auteurs, et peut suivre les nouvelles versions de Minecraft.

## Le wiki

Ce wiki est hébergé **à part du serveur de jeu** : il reste accessible même pendant une maintenance.
