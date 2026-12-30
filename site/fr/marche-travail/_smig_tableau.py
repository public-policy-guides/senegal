"""Tableau « Le SMIG période par période » (date d'effet, taux horaire et mensuel, texte qui le fixe),
lisible sur mobile (trois colonnes). Lu par _salaire_minimum.qmd (Q377 a, 30/12/2026) ; une note peut
être posée sous une ligne (Q378 c : note de ligne en plus de l'encadré)."""
import csv
from html import escape

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]
ANCRE = "smig-periodes"


def date_fr(iso: str) -> str:
    a, m, j = iso.split("-")
    return f"{'1er' if j == '01' else int(j)} {MOIS[int(m) - 1]} {a}"


def _nombre(x: str) -> str:
    dec = len(x.split(".")[1]) if "." in x else 0
    return f"{float(x):,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def _url_jo(disp, numero: str) -> str | None:
    """Adresse du fascicule du J.O. n° ``numero`` parmi les textes des étapes du dispositif."""
    for e in disp.etapes:
        for t in e.textes:
            url = getattr(t, "url", None) or ""
            if f"JO-{numero}" in url:
                return url
    return None


def tableau(csv_path, disp, notes: dict[str, str] | None = None) -> str:
    """Une ligne par période ; ``notes`` : date d'effet → note affichée sous la ligne."""
    notes = notes or {}
    h = [f'<table class="table table-sm smig-periodes" id="{ANCRE}">',
         "<caption>Le SMIG période par période (régime de 40 heures) : chaque ligne s'ouvre à sa "
         "date d'effet</caption>",
         '<thead><tr><th>Depuis le<br><span class="small">(date d\'effet)</span></th>'
         '<th>Taux horaire<br><span class="small">(mensuel, 173,33 h)</span></th>'
         "<th>Texte qui le fixe</th></tr></thead><tbody>"]
    for r in csv.DictReader(open(csv_path, encoding="utf-8")):
        d = r["date_effet"]
        numero, _, pub = r["jo"].partition(" du ")
        texte = escape(r["texte"])
        url = _url_jo(disp, numero.strip())
        if url:
            texte = f'<a href="{escape(url)}">{texte}</a>'
        jo = f"J.O. n°\u00a0{escape(numero.strip())}" + (f" du {date_fr(pub.strip())}" if pub else "")
        classe = ' class="smig-avec-note"' if d in notes else ""
        h.append(f"<tr{classe}><td>{date_fr(d)}</td>"
                 f'<td>{_nombre(r["montant_horaire"])}\u00a0F<br>'
                 f'<span class="small">({_nombre(r["montant_mensuel"])}\u00a0F)</span></td>'
                 f'<td class="small">{texte}, {jo}, p.\u00a0{escape(r["page"])}</td></tr>')
        if d in notes:
            h.append(f'<tr class="smig-note"><td colspan="3">{notes[d]}</td></tr>')
    h.append("</tbody></table>")
    return STYLE + "\n" + "\n".join(h)


STYLE = """<style>
.smig-periodes caption { caption-side: top; font-weight: 600; }
.smig-periodes td, .smig-periodes th { vertical-align: top; }
.smig-periodes tr.smig-avec-note td { border-bottom: none; background: #fff8e1; }
.smig-periodes tr.smig-note td { background: #fff8e1; font-size: .9em; padding-top: .2rem; }
</style>"""
