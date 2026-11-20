# Décision 008 : une file de messages pour les confirmations de paiement

Date : 24 octobre 2026
Statut : acceptée
Porteuse : Inès Faure

## Contexte
L’incident du 17 octobre a montré qu’un appel synchrone au prestataire de paiement bloque tout le service sous la charge.

## Décision
Les confirmations de paiement passent désormais par une file de messages. Le service les traite à son rythme et rejoue les échecs.

## Conséquences
Un message peut être traité avec quelques secondes de retard. Les écrans affichent « paiement en cours de confirmation ».
