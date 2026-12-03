# Landing page – Recueil des opportunités 2027 (Business Academy)

Site statique (HTML/CSS/JS, sans build), déployé sur Vercel.

## Brancher la page

Tout se règle dans `config.js` :

- `WHATSAPP_NUMBER` : numéro WhatsApp Business, format international sans `+` ni espace (ex. `2376XXXXXXXX`).
- `META_PIXEL_ID` : identifiant du Meta Pixel (vide = désactivé).
- `CAPI_ENDPOINT` : URL d'un futur endpoint Conversions API (vide = rien n'est envoyé).
- `TESTIMONIALS` : témoignages authentiques uniquement, avec l'accord de l'acheteur.

Chaque `git push` sur `main` redéploie le site.

## Événements Meta

- `PageView` au chargement
- `ViewContent` quand le visiteur atteint l'aperçu des pages ou l'offre (une fois)
- `Contact` au clic sur un bouton WhatsApp (avec l'emplacement du bouton et les UTM)
- Jamais de `Purchase` depuis la page : à envoyer côté serveur après confirmation réelle du paiement.

Les paramètres UTM (et `fbclid`) sont conservés 30 jours dans le navigateur et joints aux événements.
