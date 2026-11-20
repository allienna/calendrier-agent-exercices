# Incident : paiements bloqués

Date : 17 octobre 2026
Équipes : produit et plateforme
Durée : 2 h 30

## Ce qui s’est passé
Les confirmations de paiement n’arrivaient plus. 312 commandes sont restées en attente.

## Résolution
Tom Girard a relancé le service de confirmation et rejoué les messages perdus. Inès Faure a prévenu les clients concernés.

## Cause
Le service de confirmation appelait le prestataire de paiement de façon synchrone et saturait sous la charge.
