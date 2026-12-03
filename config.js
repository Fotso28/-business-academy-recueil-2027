/*
 * ============================================================
 *  BUSINESS ACADEMY — CONFIGURATION DE LA LANDING PAGE
 *  C'est le seul fichier à modifier pour brancher la page.
 * ============================================================
 */
window.BA_CONFIG = {
  /* Numéro WhatsApp Business officiel, format international,
     sans le signe + et sans espace. Exemple : "2376XXXXXXXX".
     Tant que la valeur contient des X, les boutons ne mènent à aucun compte. */
  WHATSAPP_NUMBER: "237699398361",

  /* Message prérempli envoyé au clic sur un bouton de commande. */
  WHATSAPP_MESSAGE:
    "Bonjour Business Academy ! 👋\n\n" +
    "Je souhaite commander le recueil « Opportunités d'études et de travail à l'international – Édition 2027 ».\n\n" +
    "J'ai découvert votre offre promotionnelle à 2 900 FCFA au lieu de 22 000 FCFA.\n\n" +
    "Pouvez-vous m'indiquer les modalités de paiement et de réception du recueil ?",

  /* Message prérempli de la version anglaise (/en). */
  WHATSAPP_MESSAGE_EN:
    "Hello Business Academy! 👋\n\n" +
    "I would like to order the collection “International Study and Work Opportunities – 2027 Edition”.\n\n" +
    "I saw your special offer at 2,900 FCFA instead of 22,000 FCFA.\n\n" +
    "Could you tell me how to pay and how I will receive the collection?",

  /* Ajoute au message une ligne « Réf. : source / campagne » quand le visiteur
     arrive avec des paramètres UTM. Utile pour savoir quelle publicité a amené
     la vente. Désactivé par défaut pour garder le message exact. */
  APPEND_REF_TO_MESSAGE: false,

  /* Meta Pixel : un ou plusieurs identifiants séparés par une virgule. Vide = pixel désactivé.
     Événements envoyés : PageView (chargement), ViewContent (consultation de
     l'aperçu ou de l'offre), Contact (clic WhatsApp). Jamais de Purchase ici. */
  META_PIXEL_ID: "1678475877388504",

  /* Conversions API (plus tard) : URL d'un endpoint serveur qui recevra une copie
     de chaque événement (avec le même event_id pour la déduplication).
     Vide = rien n'est envoyé. */
  CAPI_ENDPOINT: "",

  /* Produit (utilisé pour les événements Meta). */
  PRODUCT: {
    id: "recueil-opportunites-2027",
    name: "Recueil des opportunités d'études et de travail à l'international – Édition 2027",
    name_en: "International Study and Work Opportunities – 2027 Edition",
    price: 2900,
    currency: "XAF"
  },

  /* Témoignages AUTHENTIQUES uniquement, avec l'accord écrit de l'acheteur.
     Laisser vide tant qu'il n'y en a pas : la section affiche alors les preuves vérifiables.
     Format :
     { prenom: "Prénom", ville: "Douala", texte: "Son commentaire réel.", photo: "assets/img/temoignages/prenom.webp" }
     (photo facultative ; jamais d'image générée pour représenter un acheteur) */
  TESTIMONIALS: []
};
