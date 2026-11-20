# Incident : panne du DNS interne

Date : 3 octobre 2026
Équipe : plateforme
Durée : 47 minutes

## Ce qui s’est passé
Le serveur DNS interne a cessé de répondre après une mise à jour de configuration. Les services ne se trouvaient plus entre eux.

## Résolution
Léa Moreau a restauré la configuration précédente, puis a ajouté un second serveur DNS en secours.

## Cause
Une faute de frappe dans un fichier de zone, déployée sans relecture.
