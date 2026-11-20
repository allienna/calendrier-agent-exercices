# Décision 007 : on garde PostgreSQL

Date : 30 septembre 2026
Statut : acceptée
Porteur : Karim Benali

## Contexte
L’équipe a étudié une migration vers une base clé-valeur gérée pour réduire l’exploitation.

## Décision
On garde PostgreSQL. Les commandes et les paiements ont besoin de transactions sur plusieurs tables, que la base clé-valeur ne garantit pas simplement.

## Conséquences
On automatise les sauvegardes et les montées de version de PostgreSQL d’ici fin décembre.
