# Incident : quota de stockage des journaux atteint

Date : 29 octobre 2026
Équipe : plateforme
Durée : 35 minutes

## Ce qui s’est passé
Le disque de la base des journaux applicatifs s’est rempli. Les nouveaux journaux étaient perdus.

## Résolution
Léa Moreau a supprimé les journaux de plus de 90 jours et réduit la durée de rétention par défaut.

## Cause
La rétention n’avait jamais été configurée depuis la création de la base.
