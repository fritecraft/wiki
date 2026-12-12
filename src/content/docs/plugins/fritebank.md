---
title: "fritebank"
description: "fritebank tient la banque de Fritecraft : un compte en émeraudes commun à tous les mondes, le guichet, les paiements entre joueurs et l'historique."
sidebar:
  order: 3
---

<!-- Page écrite à la main (12/12/2026). Résumé : le détail est sur la page Économie et banque (fritecraft/economie.md). -->

<img src="/pages/accueil/emerald.png" alt="Émeraude" width="64" height="64" style="float: right; margin-left: 1rem;">

**fritebank** tient la **banque** de Fritecraft. Tout est expliqué sur la page [Économie et banque](/fritecraft/economie/) ; en bref :

- **un compte en émeraudes par joueur**, ouvert dès la première connexion, **le même dans tous les mondes** ;
- **des émeraudes à virgule** : les centimes des ventes et des récompenses sont gardés ;
- **le guichet** pour déposer vos émeraudes et vos blocs d'émeraude, ou en retirer ;
- **les paiements entre joueurs**, gratuits, même si l'autre joueur est ailleurs ou déconnecté ;
- **l'historique** de vos mouvements, avec des libellés clairs (boutique, paiement d'un joueur…) ;
- **le classement** des comptes les mieux garnis ;
- **la sûreté** : une opération se fait entièrement ou pas du tout, et chaque mouvement est inscrit au journal de la banque.

Les [boutiques](/plugins/friteshop/), les collections, les warps et les autres plugins de Fritecraft paient et encaissent directement sur ce compte.

## Commandes

| Commande | Effet |
| --- | --- |
| `/banque` | ouvre le guichet |
| `/banque solde` | votre solde dans le tchat |
| `/banque deposer` | dépose toutes vos émeraudes ordinaires (`/banque deposer main` : la pile tenue en main) |
| `/banque retirer <nombre>` | retire des émeraudes (`blocs` à la fin pour des blocs, `tout` à la place du nombre pour tout ce qui tient dans votre sac) |
| `/banque historique` | vos derniers mouvements |
| `/banque classement` | les dix comptes les mieux garnis |
| `/payer <joueur> <montant>` | payer un autre joueur (aussi `/pay`) |
