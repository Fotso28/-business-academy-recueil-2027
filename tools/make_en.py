"""Génère la version anglaise (en/index.html) à partir de la page française (index.html).

Usage : python3 tools/make_en.py   (depuis la racine du site)
Chaque texte français doit être trouvé exactement le nombre de fois indiqué,
sinon le script s'arrête : après une modification de index.html, mettre à jour la paire concernée.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://business-academy-recueil-2027.vercel.app'

# (français, anglais, occurrences attendues) — appliqué dans l'ordre
PAIRS = [
    # --- head ---
    ('<html lang="fr">', '<html lang="en">', 1),
    ('<title>Recueil des opportunités d’études et de travail à l’international – Édition 2027 | Business Academy</title>',
     '<title>International Study and Work Opportunities for Cameroonian Applicants – 2027 Edition | Business Academy</title>', 1),
    ('content="66 programmes de bourses, stages, recherche et carrières internationales accessibles aux candidats camerounais, réunis dans un seul recueil. Offre spéciale édition 2027 : 2 900 FCFA."',
     'content="66 international scholarship, internship, research and career programmes open to Cameroonian applicants, gathered in one collection. 2027 edition special offer: 2,900 FCFA."', 1),
    ('<meta property="og:locale" content="fr_FR">\n<meta property="og:locale:alternate" content="en_GB">',
     '<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="fr_FR">', 1),
    ('content="66 opportunités d’études et de travail à l’international pour les Camerounais – Édition 2027"',
     'content="66 international study and work opportunities for Cameroonian applicants – 2027 Edition"', 1),
    ('content="Bourses, stages, recherche et carrières : 66 programmes documentés, avec conditions d’éligibilité et sources officielles. 2 900 FCFA."',
     'content="Scholarships, internships, research and careers: 66 documented programmes, with eligibility criteria and official sources. 2,900 FCFA."', 1),
    (f'{SITE}/assets/img/og-image-fr-v3.jpg', f'{SITE}/assets/img/og-image-en-v2.jpg', 1),
    (f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{SITE}/en">', 1),
    (f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{SITE}/en">', 1),

    # --- header ---
    ('<a class="skip" href="#contenu">Aller au contenu</a>', '<a class="skip" href="#contenu">Skip to content</a>', 1),
    ('aria-label="Business Academy, accueil"', 'aria-label="Business Academy, home"', 1),
    ('<a class="lang-switch" href="/en" data-lang-switch="en" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="lang-switch" href="/" data-lang-switch="fr" hreflang="fr" lang="fr" aria-label="Version française">FR</a>', 1),
    ('Commander sur WhatsApp', 'Order on WhatsApp', 2),

    # --- hero ---
    ('Et si ta prochaine opportunité se trouvait à l’étranger&nbsp;?', 'What if your next opportunity were abroad?', 1),
    ('66&nbsp;programmes de bourses, stages, recherche et carrières internationales accessibles aux candidats camerounais, réunis dans un seul recueil.',
     '66&nbsp;international scholarship, internship, research and career programmes open to Cameroonian applicants, gathered in one collection.', 1),
    ('>66 programmes documentés<', '>66 documented programmes<', 3),
    ('<li>Destiné aux candidats camerounais</li>', '<li>For Cameroonian applicants</li>', 1),
    ('<li>Édition 2027</li>', '<li>2027 Edition</li>', 1),
    ('alt="Couverture du Recueil des opportunités d’études et de travail à l’international pour les Camerounais, édition 2027, Business Academy"',
     'alt="Cover of the collection of international study and work opportunities for Cameroonians, 2027 edition, Business Academy (in French)"', 1),
    ('<span class="price__offer">Offre spéciale édition 2027</span>', '<span class="price__offer">2027 edition special offer</span>', 2),
    ('Prix de référence <del>10&#8239;000&nbsp;FCFA</del>', 'Reference price <del>10,000&nbsp;FCFA</del>', 4),
    ('Tu économises 7&#8239;100&nbsp;FCFA', 'You save 7,100&nbsp;FCFA', 1),
    ('Découvrir les 66 opportunités', 'Discover the 66 opportunities', 1),
    ('<span>Commande et renseignements directement sur WhatsApp.</span>', '<span>Order and ask your questions directly on WhatsApp.</span>', 1),
    ('<strong>Recueil numérique – Édition 2027</strong>', '<strong>Digital collection – 2027 Edition, written in French</strong>', 1),

    # --- deadline countdown ---
    ('<p class="deadline__intro" id="deadline-title">Prochaine date limite parmi les programmes du recueil</p>',
     '<p class="deadline__intro" id="deadline-title">Next deadline among the programmes in the collection</p>', 1),

    # --- story ---
    ('alt="Jeune diplômée assise sous un arbre devant un bâtiment universitaire, l’air pensif"',
     'alt="Young graduate sitting under a tree in front of a university building, looking thoughtful"', 1),
    ('alt="Jeune femme qui fait des recherches sur son ordinateur et son téléphone"', 'alt="Young woman searching on her laptop and phone"', 1),
    ('Mireille est un personnage illustratif, inspiré de situations courantes. Ce n’est pas un témoignage client. Photos d’illustration.',
     'Mireille is an illustrative character, inspired by common situations. This is not a customer testimonial. Illustrative photos.', 1),
    ('Le problème n’est pas toujours le manque de compétences. Parfois, c’est simplement le manque d’information.',
     'The problem isn’t always a lack of skills. Sometimes it’s simply a lack of information.', 1),
    ('Mireille est une jeune diplômée camerounaise. Elle a travaillé dur pour obtenir son diplôme, avec un rêve en tête&nbsp;: poursuivre ses études à l’étranger, ou rejoindre une organisation internationale.',
     'Mireille is a young Cameroonian graduate. She worked hard for her degree, with one dream in mind: to study abroad, or to join an international organisation.', 1),
    ('Mais une question revient sans cesse&nbsp;: où chercher&nbsp;?', 'But one question keeps coming back: where should she look?', 1),
    ('Elle fait défiler des pages Facebook, enchaîne les recherches sur Google, tombe sur des annonces déjà closes. Devant chaque programme, le même doute&nbsp;: est-ce que les Camerounais peuvent seulement postuler&nbsp;?',
     'She scrolls through Facebook pages, runs search after search on Google, and keeps landing on calls that have already closed. With every programme comes the same doubt: can Cameroonians even apply?', 1),
    ('Un jour, elle réalise qu’il existe des programmes internationaux dont elle ignorait complètement l’existence. Certains correspondaient à son profil. Pour l’un d’eux, la date limite était passée depuis deux semaines.',
     'One day, she realises there are international programmes she had never even heard of. Some matched her profile. For one of them, the deadline had passed two weeks earlier.', 1),
    ('Combien d’opportunités passent à côté de nous simplement parce que nous ne savons pas où les trouver&nbsp;?',
     'How many opportunities pass us by simply because we don’t know where to find them?', 1),

    # --- solution ---
    ('Nous avons décidé de regrouper ces opportunités dans un seul recueil.', 'So we gathered these opportunities in one collection.', 1),
    ('Business Academy a conçu un recueil pratique qui rassemble 66&nbsp;programmes d’études et de travail à l’international accessibles aux candidats camerounais.',
     'Business Academy has put together a practical collection of 66&nbsp;international study and work programmes open to Cameroonian applicants.', 1),
    ('alt="Deux jeunes diplômés en toge sur un campus universitaire"', 'alt="Two young graduates in gowns on a university campus"', 1),
    ('alt="Deux jeunes techniciens en casque de chantier consultent un document dans une salle technique"', 'alt="Two young technicians in hard hats reading a document in a plant room"', 1),
    ('alt="Deux chercheurs en blouse blanche au travail dans un laboratoire"', 'alt="Two researchers in lab coats working in a laboratory"', 1),
    ('alt="Deux jeunes professionnels travaillent sur un ordinateur portable dans un bureau"', 'alt="Two young professionals working on a laptop in an office"', 1),
    ('<h3>Bourses d’études</h3>', '<h3>Scholarships</h3>', 1),
    ('Découvre des programmes de financement pour poursuivre tes études dans différents pays.', 'Discover funding programmes to continue your studies in different countries.', 1),
    ('<h3>Stages internationaux</h3>', '<h3>International internships</h3>', 1),
    ('Explore des possibilités de stages auprès d’institutions et d’organisations internationales.', 'Explore internship opportunities with international institutions and organisations.', 1),
    ('<h3>Recherche</h3>', '<h3>Research</h3>', 1),
    ('Identifie des programmes de recherche et des possibilités de développement scientifique.', 'Find research programmes and opportunities to grow as a scientist.', 1),
    ('<h3>Carrières internationales</h3>', '<h3>International careers</h3>', 1),
    ('Découvre des opportunités professionnelles correspondant à tes qualifications.', 'Discover professional opportunities that match your qualifications.', 1),
    ('Photos d’ambiance issues du recueil.', 'Mood photos taken from the collection.', 1),
    ('Obtenir mon exemplaire sur WhatsApp', 'Get my copy on WhatsApp', 1),

    # --- real examples ---
    ('Ces opportunités existent réellement. Voici quelques exemples.', 'These opportunities are real. Here are a few examples.', 1),
    ('Trois fiches parmi les 66 du recueil, résumées ici avec le lien vers leur source officielle.',
     'Three of the 66 programme sheets in the collection, summarised here with a link to their official source.', 1),
    ('<span>Türkiye</span><span>Bourse d’études</span>', '<span>Türkiye</span><span>Scholarship</span>', 1),
    ('Programme de bourses du gouvernement turc', 'Scholarship programme of the Turkish government', 1),
    ('<dt>Profils recherchés</dt>', '<dt>Who can apply</dt>', 3),
    ('Candidats de la licence au doctorat. Moins de 21&nbsp;ans pour la licence, 30&nbsp;ans pour le master, 35&nbsp;ans pour le doctorat. Résultats minimum&nbsp;: 70&nbsp;% en licence, 75&nbsp;% aux cycles supérieurs, 90&nbsp;% en médecine, dentaire et pharmacie.',
     'Applicants from bachelor’s to PhD level. Under 21 for a bachelor’s, under 30 for a master’s, under 35 for a PhD. Minimum grades: 70% for a bachelor’s, 75% for graduate studies, 90% for medicine, dentistry and pharmacy.', 1),
    ('<dt>Ce que prévoit la bourse</dt>', '<dt>What the scholarship covers</dt>', 1),
    ('Placement à l’université, frais de scolarité, allocation mensuelle, logement, assurance santé, un an de cours de turc, billet d’avion en début et en fin d’études.',
     'University placement, tuition fees, a monthly stipend, accommodation, health insurance, a one-year Turkish language course, and a flight ticket at the start and end of your studies.', 1),
    ('<dt>Calendrier</dt>', '<dt>Timeline</dt>', 3),
    ('Candidatures chaque année du 10&nbsp;janvier au 20&nbsp;février sur le portail officiel. Vérifier l’annonce 2027.',
     'Applications open every year from 10&nbsp;January to 20&nbsp;February on the official portal. Check the 2027 call.', 1),
    ('Fiche page&nbsp;74 du recueil', 'Page&nbsp;74 of the collection', 1),
    ('Fiche page&nbsp;58 du recueil', 'Page&nbsp;58 of the collection', 1),
    ('Fiche page&nbsp;29 du recueil', 'Page&nbsp;29 of the collection', 1),
    ('>Source officielle</a>', '>Official source</a>', 3),
    ('<span>Canada</span><span>Master en physique théorique</span>', '<span>Canada</span><span>Master’s in theoretical physics</span>', 1),
    ('Perimeter Institute et Université de Waterloo', 'Perimeter Institute and University of Waterloo', 1),
    ('Diplômés de premier cycle en physique ou dans un domaine proche, avec de solides bases en mécanique, électromagnétisme, relativité, physique quantique et physique statistique. Programme ouvert aux candidats du monde entier.',
     'Graduates of a bachelor’s in physics or a related field, with a solid grounding in mechanics, electromagnetism, relativity, quantum and statistical physics. Open to applicants from all over the world.', 1),
    ('<dt>Ce que prévoit le programme</dt>', '<dt>What the programme offers</dt>', 1),
    ('Un master intensif d’un an, diplôme délivré par l’Université de Waterloo. La bourse complète, examinée lors de l’admission, couvre la scolarité, le logement, les repas, une allocation de vie, l’assurance santé, le matériel et un complément pour le voyage.',
     'An intensive one-year master’s, with the degree awarded by the University of Waterloo. The full scholarship, assessed at admission, covers tuition, housing, meals, a living allowance, health insurance, equipment and a travel supplement.', 1),
    ('Promotion 2027&nbsp;: dossiers reçus avant le 24&nbsp;janvier 2027 (23&nbsp;h&nbsp;59, heure de Toronto) examinés en priorité.',
     '2027 cohort: applications received by 24&nbsp;January 2027 (11:59&nbsp;pm Toronto time) get priority consideration.', 1),
    ('<span>Suisse</span><span>Stage d’été</span>', '<span>Switzerland</span><span>Summer internship</span>', 1),
    ('CERN, Organisation européenne pour la recherche nucléaire, Genève', 'CERN, European Organization for Nuclear Research, Geneva', 1),
    ('Étudiants en licence ou en master (pas en doctorat) en physique, ingénierie, informatique ou mathématiques, avec au moins six semestres d’études universitaires achevés et un bon niveau d’anglais. Appel ouvert aux pays membres et non membres du CERN.',
     'Bachelor’s or master’s students (not PhD) in physics, engineering, computing or mathematics, with at least six semesters of university studies completed and good English. Open to CERN member and non-member states.', 1),
    ('<dt>Ce que prévoit le stage</dt>', '<dt>What the internship offers</dt>', 1),
    ('Environ deux mois au CERN, allocation de 94&nbsp;CHF nets par jour, assurance santé du CERN, participation aux frais de voyage selon la situation, aide pour trouver un logement (à payer).',
     'About two months at CERN, an allowance of 94&nbsp;CHF net per day, CERN health insurance, a contribution to travel costs depending on your situation, and help finding (paid) accommodation.', 1),
    ('Clôture le 21&nbsp;janvier 2027 à 23&nbsp;h&nbsp;59, heure de Genève.', 'Closes on 21&nbsp;January 2027 at 11:59&nbsp;pm Geneva time.', 1),
    ('Les conditions et modalités varient selon les programmes. Consulte les sources officielles avant de candidater. Informations du recueil vérifiées le 29&nbsp;novembre 2026, recoupées avec les sites officiels le 3&nbsp;décembre 2026.',
     'Conditions and procedures vary from one programme to another. Check the official sources before applying. Information in the collection checked on 29&nbsp;November 2026 and cross-checked with the official websites on 3&nbsp;December 2026.', 1),
    ('Profiter de l’offre', 'Get the offer', 1),

    # --- profiles ---
    ('Ce recueil peut t’intéresser si…', 'This collection is for you if…', 1),
    ('alt="Étudiante qui travaille en bibliothèque"', 'alt="Student working in a library"', 1),
    ('alt="Jeune diplômée souriante en toge, son diplôme à la main"', 'alt="Smiling young graduate in a gown, holding her diploma"', 1),
    ('alt="Chercheuse en blouse blanche dans un laboratoire"', 'alt="Researcher in a lab coat in a laboratory"', 1),
    ('alt="Jeune professionnelle en tailleur au bureau"', 'alt="Young professional in a suit at the office"', 1),
    ('<h3>Tu es étudiant</h3><p>Tu souhaites poursuivre tes études à l’étranger et tu recherches des possibilités de financement.</p>',
     '<h3>You’re a student</h3><p>You want to study abroad and you’re looking for funding.</p>', 1),
    ('<h3>Tu es jeune diplômé</h3><p>Tu recherches un stage, une expérience internationale ou un programme professionnel.</p>',
     '<h3>You’re a recent graduate</h3><p>You’re looking for an internship, international experience or a professional programme.</p>', 1),
    ('<h3>Tu es dans un domaine scientifique</h3><p>Tu recherches des programmes de recherche, des formations avancées ou des opportunités académiques.</p>',
     '<h3>You work in a scientific field</h3><p>You’re looking for research programmes, advanced training or academic opportunities.</p>', 1),
    ('<h3>Tu es jeune professionnel</h3><p>Tu souhaites découvrir des possibilités de carrière à l’international.</p>',
     '<h3>You’re a young professional</h3><p>You want to explore international career opportunities.</p>', 1),
    ('L’essentiel est d’identifier les programmes qui correspondent réellement à ton profil, tes compétences et tes qualifications.',
     'What matters is finding the programmes that truly match your profile, skills and qualifications.', 1),
    ('Commander mon recueil', 'Order my collection', 1),

    # --- preview ---
    ('Découvre ce que tu vas retrouver à l’intérieur.', 'See what you’ll find inside.', 1),
    ('Six pages extraites telles quelles du recueil, sur 169. Fais défiler pour feuilleter.',
     'Six pages taken as they are from the collection, out of 169. The collection is written in French. Scroll to flip through.', 1),
    ('aria-label="Pages du recueil, défilement horizontal"', 'aria-label="Pages of the collection, horizontal scrolling"', 1),
    ('alt="Page 1 : couverture du recueil"', 'alt="Page 1: cover of the collection"', 1),
    ('<b>La couverture</b>', '<b>The cover</b>', 1),
    ('alt="Page 74 : fiche Türkiye Scholarships"', 'alt="Page 74: Türkiye Scholarships sheet"', 1),
    ('<b>Une fiche bourse : Türkiye Scholarships</b>', '<b>A scholarship sheet: Türkiye Scholarships</b>', 1),
    ('alt="Page 29 : fiche CERN Summer Student Programme"', 'alt="Page 29: CERN Summer Student Programme sheet"', 1),
    ('<b>Une fiche stage : CERN Summer Student</b>', '<b>An internship sheet: CERN Summer Student</b>', 1),
    ('alt="Page 112 : fiche bourses de recherche de l’Université de Melbourne"', 'alt="Page 112: University of Melbourne research scholarships sheet"', 1),
    ('<b>Une fiche recherche : Université de Melbourne</b>', '<b>A research sheet: University of Melbourne</b>', 1),
    ('alt="Page 59 : préparer sa candidature au programme Perimeter Scholars International"', 'alt="Page 59: preparing an application to Perimeter Scholars International"', 1),
    ('<b>La suite d’une fiche : démarches et pièces à réunir</b>', '<b>The second page of a sheet: steps and documents to gather</b>', 1),
    ('alt="Page 13 : éligibilité et calendrier"', 'alt="Page 13: eligibility and timeline"', 1),
    ('<b>Comprendre l’éligibilité et le calendrier</b>', '<b>Understanding eligibility and timelines</b>', 1),
    ('aria-label="Pages précédentes">Précédent</button>', 'aria-label="Previous pages">Previous</button>', 1),
    ('aria-label="Pages suivantes">Suivant</button>', 'aria-label="Next pages">Next</button>', 1),
    ('data-count>Page 1 sur 6</span>', 'data-count>Page 1 of 6</span>', 1),
    ('Ce n’est pas une simple liste de liens. C’est un recueil documentaire conçu pour t’aider à identifier les opportunités et à mieux organiser tes recherches.',
     'It’s not just a list of links. It’s a documented collection designed to help you identify opportunities and organise your search better.', 1),
    ('Acheter à 2&#8239;900&nbsp;FCFA', 'Buy for 2,900&nbsp;FCFA', 1),

    # --- trust ---
    ('La confiance se construit avec des expériences réelles.', 'Trust is built on real experiences.', 1),
    ('Nous publierons ici les avis de nos lecteurs, avec leur accord. En attendant, voici ce que tu peux vérifier par toi-même.',
     'We will publish our readers’ reviews here, with their consent. In the meantime, here is what you can check for yourself.', 1),
    ('<span>programmes documentés</span>', '<span>documented programmes</span>', 1),
    ('<span>avec une éligibilité confirmée pour les Camerounais</span>', '<span>with eligibility confirmed for Cameroonians</span>', 1),
    ('<span>accessibles sous conditions particulières</span>', '<span>open under specific conditions</span>', 1),
    ('<span>pages, avec liens cliquables</span>', '<span>pages, with clickable links</span>', 1),
    ('<h3>Répartition des 66 programmes</h3>', '<h3>Breakdown of the 66 programmes</h3>', 1),
    ('<td>Bourses d’études</td>', '<td>Scholarships</td>', 1),
    ('<td>Stages</td>', '<td>Internships</td>', 1),
    ('<td>Bourses de recherche</td>', '<td>Research grants</td>', 1),
    ('<td>Formations</td>', '<td>Training programmes</td>', 1),
    ('<td>Jeunes professionnels</td>', '<td>Young professionals</td>', 1),
    ('<td>Doctorat</td>', '<td>PhD</td>', 1),
    ('<td>Volontariat</td>', '<td>Volunteering</td>', 1),
    ('<h3>Les destinations du recueil</h3>', '<h3>Destinations in the collection</h3>', 1),
    ('Gouvernements, universités et institutions internationales, classés par destination comme dans l’ouvrage.',
     'Governments, universities and international institutions, grouped by destination as in the collection.', 1),
    ('<h4>Amérique <span>', '<h4>Americas <span>', 1),
    ('<h4>Asie <span>', '<h4>Asia <span>', 1),
    ('<h4>Afrique <span>', '<h4>Africa <span>', 1),
    ('<h4>Océanie <span>', '<h4>Oceania <span>', 1),
    ('<h4>Plusieurs pays <span>', '<h4>Multiple countries <span>', 1),
    ('<li>Fulbright Cameroun</li>', '<li>Fulbright Cameroon</li>', 1),
    ('<li>Banque africaine de développement</li>', '<li>African Development Bank</li>', 1),
    ('<li>Université de Melbourne</li>', '<li>University of Melbourne</li>', 1),
    ('>et 16 autres<', '>and 16 more<', 1), ('>et 14 autres<', '>and 14 more<', 1), ('>et 11 autres<', '>and 11 more<', 1),
    ('>et 9 autres<', '>and 9 more<', 1), ('>et 3 autres<', '>and 3 more<', 1), ('>et 7 autres<', '>and 7 more<', 1),
    ('Chaque fiche renvoie à ses sources officielles, réunies en annexe du recueil et vérifiées le 29&nbsp;novembre 2026.',
     'Each sheet links to its official sources, listed in the appendix of the collection and checked on 29&nbsp;November 2026.', 1),
    ('Les organismes cités ne sont pas partenaires de Business Academy et restent seuls responsables de leurs sélections.',
     'The organisations mentioned are not partners of Business Academy and remain solely responsible for their selections.', 1),

    # --- offer ---
    ('alt="Couverture du recueil, édition 2027"', 'alt="Cover of the collection, 2027 edition"', 2),
    ('Accède aux 66 opportunités internationales de l’édition 2027', 'Get the 66 international opportunities of the 2027 edition', 1),
    ('<li>Bourses d’études internationales</li>', '<li>International scholarships</li>', 1),
    ('<li>Stages internationaux</li>', '<li>International internships</li>', 1),
    ('<li>Programmes de recherche</li>', '<li>Research programmes</li>', 1),
    ('<li>Opportunités de carrière</li>', '<li>Career opportunities</li>', 1),
    ('<li>Informations sur les conditions d’éligibilité</li>', '<li>Information on eligibility criteria</li>', 1),
    ('<li>Sources et liens utiles</li>', '<li>Sources and useful links</li>', 1),
    ('Économie&nbsp;: 7&#8239;100&nbsp;FCFA', 'You save 7,100&nbsp;FCFA', 1),
    ('Commander à 2&#8239;900&nbsp;FCFA', 'Order for 2,900&nbsp;FCFA', 1),
    ('WhatsApp s’ouvre avec ton message de commande déjà rédigé.', 'WhatsApp opens with your order message already written. The collection is in French.', 1),
    ('<h3>Comment se passe la commande</h3>', '<h3>How ordering works</h3>', 1),
    ('Tu cliques sur le bouton&nbsp;: WhatsApp s’ouvre avec ton message prêt à envoyer.', 'You tap the button: WhatsApp opens with your message ready to send.', 1),
    ('Notre équipe te répond et t’indique les modalités de paiement.', 'Our team replies and tells you how to pay.', 1),
    ('Après confirmation du paiement, tu reçois le recueil numérique par le canal convenu.', 'Once your payment is confirmed, you receive the digital collection through the agreed channel.', 1),

    # --- FAQ ---
    ('>Questions fréquentes<', '>Frequently asked questions<', 1),
    ('<details><summary>Ce recueil est-il destiné aux Camerounais&nbsp;?</summary><p>Oui. Il regroupe des programmes auxquels les ressortissants camerounais peuvent être éligibles, selon les conditions propres à chaque programme.</p></details>',
     '<details><summary>Is this collection meant for Cameroonians?</summary><p>Yes. It brings together programmes that Cameroonian nationals may be eligible for, depending on each programme’s own conditions.</p></details>\n'
     '      <details><summary>Is the collection available in English?</summary><p>No. The 2027 edition is written in French. Programme names and official links are given as they are, and many of the official websites are available in English.</p></details>', 1),
    ('<summary>Est-ce que toutes les opportunités sont entièrement financées&nbsp;?</summary><p>Non. Le recueil comprend différentes catégories&nbsp;: bourses, stages, recherche et carrières. Les modalités de financement varient selon les programmes.</p>',
     '<summary>Are all the opportunities fully funded?</summary><p>No. The collection covers different categories: scholarships, internships, research and careers. Funding varies from one programme to another.</p>', 1),
    ('<summary>Est-ce que les étudiants en licence peuvent postuler&nbsp;?</summary><p>Certains programmes sont accessibles aux étudiants de licence. Il faut consulter les critères de chaque opportunité.</p>',
     '<summary>Can bachelor’s students apply?</summary><p>Some programmes are open to bachelor’s students. Check the criteria of each opportunity.</p>', 1),
    ('<summary>Les jeunes diplômés peuvent-ils trouver des opportunités&nbsp;?</summary><p>Oui, plusieurs programmes concernent les jeunes diplômés et les professionnels, sous réserve des conditions d’éligibilité.</p>',
     '<summary>Can recent graduates find opportunities?</summary><p>Yes, several programmes are aimed at recent graduates and professionals, subject to eligibility criteria.</p>', 1),
    ('<summary>Le recueil garantit-il l’obtention d’une bourse&nbsp;?</summary><p>Non. Le recueil fournit des informations sur les opportunités et les modalités de candidature. La sélection dépend des organismes responsables.</p>',
     '<summary>Does the collection guarantee a scholarship?</summary><p>No. The collection provides information on opportunities and how to apply. Selection depends on the organisations in charge.</p>', 1),
    ('<summary>Comment commander&nbsp;?</summary><p>Clique sur l’un des boutons de commande. Tu seras directement redirigé vers notre WhatsApp Business pour finaliser ta commande.</p>',
     '<summary>How do I order?</summary><p>Tap any of the order buttons. You will be taken straight to our WhatsApp Business to complete your order.</p>', 1),
    ('<summary>Comment vais-je recevoir mon recueil&nbsp;?</summary><p>Après confirmation du paiement, notre équipe t’enverra le document numérique par le canal convenu.</p>',
     '<summary>How will I receive my collection?</summary><p>Once your payment is confirmed, our team will send you the digital document through the agreed channel.</p>', 1),
    ('<summary>Puis-je poser des questions avant de commander&nbsp;?</summary><p>Bien sûr. Notre équipe Business Academy est disponible sur WhatsApp pour répondre à tes questions.</p>',
     '<summary>Can I ask questions before ordering?</summary><p>Of course. The Business Academy team is available on WhatsApp to answer your questions.</p>', 1),

    # --- final ---
    ('Ton prochain chapitre peut commencer par une simple découverte.', 'Your next chapter can start with a simple discovery.', 1),
    ('Ne laisse pas le manque d’information limiter tes ambitions. Découvre les programmes, identifie ceux qui correspondent à ton profil et prépare tes candidatures.',
     'Don’t let a lack of information hold back your ambitions. Discover the programmes, find the ones that match your profile and prepare your applications.', 1),
    ('Je commande mon recueil sur WhatsApp', 'Order my collection on WhatsApp', 1),
    ('<p>Voyagez • Étudiez • Travaillez à l’international.</p>', '<p>Travel • Study • Work abroad.</p>', 1),

    # --- footer & order bar ---
    ('Le recueil est un ouvrage d’information. Il ne garantit ni l’obtention d’une bourse, ni un emploi, ni un visa, ni un voyage&nbsp;: la sélection appartient aux organismes responsables de chaque programme, qui ne sont pas partenaires de Business Academy.',
     'The collection is an information resource. It does not guarantee a scholarship, a job, a visa or travel: selection is made by the organisations in charge of each programme, which are not partners of Business Academy.', 1),
    ('Aucun paiement n’est effectué sur ce site. Les commandes se font uniquement sur le WhatsApp Business officiel de Business Academy. Photos d’illustration&nbsp;; l’histoire de Mireille est un récit illustratif.',
     'No payment is made on this website. Orders are placed only on Business Academy’s official WhatsApp Business. Illustrative photos; Mireille’s story is an illustrative account.', 1),
    ('<a class="foot-lang" href="/en" data-lang-switch="en" hreflang="en" lang="en">English version</a>',
     '<a class="foot-lang" href="/" data-lang-switch="fr" hreflang="fr" lang="fr">Version française</a>', 1),
    ('Recueil 2027 – 2&#8239;900&nbsp;FCFA', '2027 Collection – 2,900&nbsp;FCFA', 1),
    ('data-wa="barre-mobile" tabindex="-1">Commander</a>', 'data-wa="barre-mobile" tabindex="-1">Order</a>', 1),
    # remaining big prices (hero, offer, final)
    ('2&#8239;900<small>FCFA</small>', '2,900<small>FCFA</small>', 3),
]


def main():
    s = (ROOT / 'index.html').read_text(encoding='utf-8')
    # the EN page never redirects: remove the detection block
    a, b = s.index('<!--lang-detect-->'), s.index('<!--/lang-detect-->') + len('<!--/lang-detect-->\n')
    s = s[:a] + s[b:]
    errors = []
    for fr, en, n in PAIRS:
        c = s.count(fr)
        if c != n:
            errors.append(f'{c}x (attendu {n}) : {fr[:90]}')
            continue
        s = s.replace(fr, en)
    if errors:
        raise SystemExit('Textes introuvables :\n' + '\n'.join(errors))
    out = ROOT / 'en' / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print('OK ->', out)


if __name__ == '__main__':
    main()
