# Incident : certificat TLS expiré sur l’API publique

Date : 22 septembre 2026
Équipe : plateforme
Durée : 1 h 12

## Ce qui s’est passé
Le certificat TLS de l’API publique a expiré à 9 h 04. Les clients mobiles ont refusé toutes les connexions.

## Résolution
Karim Benali a renouvelé le certificat à la main, puis a ajouté une alerte 21 jours avant chaque expiration.

## Cause
Le renouvellement automatique échouait en silence depuis juillet.
