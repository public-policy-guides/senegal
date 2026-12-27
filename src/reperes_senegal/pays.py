"""Constantes propres au Sénégal."""

from __future__ import annotations

ISO = "SN"
CODE_EDEN = "K"  # cf. ppg_core.regions.uemoa.connectors.eden.COUNTRIES["SN"]

# Tableaux EDEN utiles, par identifiant de série du catalogue.
TABLEAUX_EDEN = {
    "sn.pib_nominal": "3",
    "sn.pib_volume": "17",
    "sn.tofe_recettes": "2",
    "sn.recettes_fiscales": "2",  # même tableau A_2, ligne KKKFP1004A0AP
    "sn.tofe_depenses": "2",  # même tableau A_2 (TOFE), ligne D1
    "sn.ipc": "5",
}

# Journal officiel : vie-publique.sn. Pas de schéma d'URL devinable ; on part d'une page de numéro
# (…/documents/<id>/JO-<n>-du-<date>) d'où l'on extrait le lien /docs/<uuid>/<fichier>.pdf.
JO_LISTING = "https://www.vie-publique.sn/documents/journal-officiel-senegal"
JO_BASE = "https://www.vie-publique.sn"
