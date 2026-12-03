# AR Dessin

Petite application web pour décalquer un modèle en réalité augmentée : l'image choisie
s'affiche en transparence par-dessus la caméra du téléphone, et l'on dessine sur papier
en suivant ses traits.

- Photo ou import d'image, zoom / rotation au doigt, transparence
- Rendus Couleur, Noir & blanc, Trait ; éclaircir, inverser, miroir, grille
- Vues Superposé / Caméra seule / Image seule, mode Dessiner verrouillé
- **Recalage** sur les traits déjà dessinés (manuel ou automatique) pour les grands dessins
- Mise au point verrouillable (Android), lampe, écran toujours allumé
- Mémorise la dernière image et les réglages ; fonctionne hors ligne une fois installée
- Tout le traitement se fait dans le téléphone : aucune image n'est envoyée

## Utilisation

- **Sur le réseau local** : lancer `Demarrer.bat` sur le PC, puis ouvrir l'adresse
  `https://…:8443` affichée, sur le téléphone.
- **En ligne / hors ligne** : le dossier `app` est publié sur GitHub Pages par
  `.github/workflows/pages.yml` ; ouvrir la page puis « Ajouter à l'écran d'accueil ».

Mode d'emploi détaillé : [LISEZMOI.txt](LISEZMOI.txt).

## Contenu

| Chemin | Rôle |
|---|---|
| `app/` | L'application (page unique, service worker, manifeste, icônes) |
| `serveur.py`, `serveur.js` | Petit serveur HTTPS local (Python ou Node.js, sans dépendance) |
| `Demarrer.bat` | Crée le certificat local si besoin et lance le serveur |
