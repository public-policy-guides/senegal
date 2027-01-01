// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
  "impot-capitation": {
    "terme": "Impôt de capitation",
    "definition": "Impôt direct forfaitaire par tête, pilier de la fiscalité coloniale française. Instauré au Sénégal par décret impérial du 4 août 1860 ; longtemps régressif, il représentait une part majeure des recettes de l'AOF et n'a reculé qu'avec la généralisation des impôts sur le revenu."
  },
  "impot-cedulaire": {
    "terme": "Impôt cédulaire",
    "definition": "Impôt frappant séparément chaque catégorie (cédule) de revenu — traitements et salaires, bénéfices industriels et commerciaux, revenus des valeurs mobilières. Hérité du modèle français (lois de 1914-1917), il précède l'impôt synthétique sur le revenu global."
  },
  "surtaxe-progressive": {
    "terme": "Surtaxe progressive",
    "definition": "Impôt progressif sur le revenu global venant coiffer les impôts cédulaires, ancêtre de l'impôt général sur le revenu (IGR). Le barème progressif actuel en est l'héritier."
  },
  "aof": {
    "terme": "Afrique occidentale française",
    "definition": "Fédération de colonies françaises (1895-1958) dont Dakar était la capitale, dotée d'un budget fédéral et de budgets territoriaux. Le cadre fiscal du Sénégal avant 1960 s'y rattache."
  },
  "annee-de-base": {
    "terme": "Année de base",
    "definition": "Année de référence des comptes nationaux : les prix de cette année servent à mesurer le PIB en volume et la structure de l'économie y est figée. Elle est périodiquement actualisée."
  },
  "rebasing": {
    "terme": "Changement de base",
    "definition": "Rénovation des comptes nationaux qui actualise l'année de base (et parfois le système comptable). Au Sénégal, le passage à la base 2014 a relevé le PIB de +29,4 %, celui à la base 2021 de +13,5 %. Un changement de base crée une rupture dans les séries."
  },
  "scn": {
    "terme": "Système de comptabilité nationale",
    "definition": "Cadre international normalisant la mesure du PIB et des agrégats. Le Sénégal est passé du SCN 1993 (base 1999) au SCN 2008 (bases 2014 puis 2021)."
  },
  "tva": {
    "terme": "Taxe sur la valeur ajoutée",
    "definition": "Impôt général sur la consommation, assis sur la valeur ajoutée à chaque stade et supporté in fine par le consommateur. Au Sénégal : taux normal de 18 %, taux réduit de 10 %."
  },
  "taux-reduit": {
    "terme": "Taux réduit (TVA)",
    "definition": "Taux de TVA inférieur au taux normal, appliqué à certains biens ou services ; au Sénégal, 10 % pour l'hébergement et la restauration d'un établissement touristique agréé."
  },
  "tarif-exterieur-commun": {
    "terme": "Tarif extérieur commun",
    "definition": "Droit de douane uniforme appliqué par les États d'une union douanière aux importations hors zone. Le TEC de la CEDEAO (depuis 2015) comporte cinq bandes : 0 %, 5 %, 10 %, 20 %, 35 %."
  },
  "prelevements-communautaires": {
    "terme": "Prélèvements communautaires",
    "definition": "Prélèvements additionnels aux droits de douane finançant les institutions régionales : redevance statistique, prélèvement communautaire de solidarité (UEMOA), prélèvement communautaire (CEDEAO)."
  },
  "quotient-familial": {
    "terme": "Quotient familial",
    "definition": "Mécanisme de parts qui module l'impôt selon la composition du foyer (conjoint, enfants à charge), traduit au Sénégal par une réduction pour charge de famille."
  },
  "charge-de-famille": {
    "terme": "Charge de famille",
    "definition": "Enfant ou personne à charge pris en compte pour le nombre de parts du foyer. Au Sénégal, chaque charge ouvre droit à une majoration du nombre de parts et à une réduction d'impôt pour charge de famille (art. 174 à 178 du Code général des impôts)."
  },
  "ipres": {
    "terme": "Institution de prévoyance retraite du Sénégal",
    "definition": "Organisme gérant la retraite des salariés du secteur privé au Sénégal, dans le cadre du Code de la sécurité sociale (loi n° 2026-19 du 3 septembre 2026, qui a remplacé la loi n° 73-37 de 1973 ; IPRES réorganisée par la loi n° 91-33 de 1991). Elle sert un régime général (vieillesse, décès) et un régime complémentaire des cadres."
  },
  "ipm": {
    "terme": "Institution de prévoyance maladie",
    "definition": "Organisme d'entreprise ou interentreprises qui prend en charge une partie des frais médicaux, pharmaceutiques et d'hospitalisation des salariés du secteur privé et de leur famille, financé par une cotisation partagée entre l'employeur et le salarié. Rendue obligatoire par la loi n° 75-50 du 3 avril 1975, réorganisée par le décret n° 2012-832 du 7 août 2012 ; depuis le Code de la sécurité sociale de 2026, gestionnaire du régime d'assurance maladie obligatoire des salariés."
  },
  "regime-cadres": {
    "terme": "Régime complémentaire des cadres (IPRES)",
    "definition": "Régime de retraite complémentaire géré par l'IPRES pour les salariés cadres, s'ajoutant au régime général. Sa cotisation porte sur la tranche de salaire supérieure au plafond du régime général."
  },
  "css": {
    "terme": "Caisse de sécurité sociale",
    "definition": "Organisme sénégalais servant les prestations familiales et réparant les accidents du travail et maladies professionnelles, financé par des cotisations patronales assises sur les salaires, dans le cadre du Code de la sécurité sociale (loi n° 2026-19 du 3 septembre 2026, qui a remplacé la loi n° 73-37 de 1973)."
  },
  "smig": {
    "terme": "Salaire minimum interprofessionnel garanti",
    "definition": "Salaire minimum légal au Sénégal. Il sert notamment de plancher à l'assiette des cotisations de sécurité sociale, qui ne peut lui être inférieure."
  },
  "tofe": {
    "terme": "Tableau des opérations financières de l'État",
    "definition": "Présentation synthétique des recettes, des dépenses et du financement de l'État selon les normes des finances publiques. Au Sénégal, il est diffusé par la BCEAO (base EDEN) et sert de cadre comptable pour situer chaque impôt dans les recettes publiques."
  },
  "prelevements-obligatoires": {
    "terme": "Prélèvements obligatoires",
    "definition": "Ensemble des impôts, taxes et cotisations sociales effectivement versés aux administrations publiques, sans contrepartie directe. Dans le plan comptes nationaux, ils réunissent les catégories « recette fiscale » et « cotisation »."
  },
  "pression-fiscale": {
    "terme": "Pression fiscale",
    "definition": "Rapport entre les recettes fiscales (ou les prélèvements obligatoires) et le produit intérieur brut, exprimé en pourcentage. Il mesure le poids du prélèvement public dans l'économie ; un ratio incluant les dons en constitue un majorant."
  }
}
;
// <<< glossaire-json
(function () {
  if (document.getElementById("glossaire-infobulles")) return;
  const bloc = document.createElement("script");
  bloc.type = "application/json";
  bloc.id = "glossaire-infobulles";
  bloc.textContent = JSON.stringify(SOCLE_GLOSSAIRE);
  document.head.appendChild(bloc);
})();
