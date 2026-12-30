"""Tableau « période par période » des pages d'essai SMIG (test de lecture, A/B). Non publié au sommaire."""
import csv
from html import escape

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]


def _date(iso: str) -> str:
    a, m, j = iso.split("-")
    return f"{'1er' if j == '01' else int(j)} {MOIS[int(m) - 1]} {a}"


def _f(x: str, dec: int) -> str:
    v = f"{float(x):,.{dec}f}".replace(",", "\u202f").replace(".", ",")
    return v


def _jo(champ: str) -> str:
    """« 7183 du 2019-06-01 » → « J.O. n° 7183 du 1er juin 2019 » : la date de publication reste visible
    (test du 14/01 sur juillet 2018, Q376 b : décret publié un an après sa date d'effet)."""
    numero, _, pub = champ.partition(" du ")
    return f"J.O. n°\u00a0{escape(numero.strip())}" + (f" du {_date(pub.strip())}" if pub else "")


def tableau(csv_path, notes: dict[str, str] | None = None) -> str:
    """Une ligne par période : depuis le (date d'effet), taux horaire et mensuel, décret.
    ``notes`` : date d'effet → note affichée sous la ligne (variante B)."""
    notes = notes or {}
    lignes = list(csv.DictReader(open(csv_path, encoding="utf-8")))
    h = ['<table class="table table-sm essai-smig">',
         '<caption>Le SMIG période par période (régime de 40 heures)</caption>',
         '<thead><tr><th>Depuis le<br><span class="small">(date d\'effet)</span></th><th>Taux horaire<br><span class="small">(mensuel, 173,33 h)</span></th>'
         '<th>Texte qui le fixe</th></tr></thead><tbody>']
    for r in lignes:
        d = r["date_effet"]
        h.append(f'<tr><td>{_date(d)}</td><td>{_f(r["montant_horaire"], 3 if len(r["montant_horaire"].split(".")[1]) == 3 else 2)}\u00a0F'
                 f'<br><span class="small">({_f(r["montant_mensuel"], 0)}\u00a0F)</span></td>'
                 f'<td class="small">{escape(r["texte"])}, {_jo(r["jo"])}, p.\u00a0{escape(r["page"])}</td></tr>')
        if d in notes:
            h.append(f'<tr class="essai-note"><td colspan="3">{notes[d]}</td></tr>')
    h.append("</tbody></table>")
    return "\n".join(h)


STYLE = """<style>
.essai-smig caption { caption-side: top; font-weight: 600; }
.essai-smig td, .essai-smig th { vertical-align: top; }
.essai-smig tr.essai-note td { border-top: none; background: #fff8e1; font-size: .9em; padding-top: .2rem; }
.essai-smig tr:has(+ tr.essai-note) td { border-bottom: none; background: #fff8e1; }
</style>"""
