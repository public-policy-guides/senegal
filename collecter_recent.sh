#!/bin/bash
# Collecte BORNÉE du JO Sénégal (ère texte natif, 2020→2026) — sans engorger la machine.
# Reprenable à l'identique (base corpus_cache.db, sha256). Garde-fou : s'arrête proprement
# si l'espace disque libre passe sous 30 Go. Relancer après coupure : ./collecter_recent.sh
# La suite (scénario A complet) passera par S3/Garage (cf. backlog socle).
set -u
cd "$(dirname "$0")"
LOG=collecte_recent.log
DE=2020; A=2026; MIN_GO_LIBRES=40
log(){ echo "[$(date '+%F %H:%M:%S')] $*" | tee -a "$LOG"; }
disque_ok(){ [ "$(df --output=avail -BG / | tail -1 | tr -dc '0-9')" -ge "$MIN_GO_LIBRES" ]; }
etape(){ local nom="$1"; shift
  local essais=0 attente=60
  until "$@" >> "$LOG" 2>&1; do
    essais=$((essais+1)); [ $essais -ge 10 ] && { log "$nom: abandon"; return 1; }
    log "$nom: échec ($essais/10), reprise dans ${attente}s"; sleep $attente
    [ $attente -lt 900 ] && attente=$((attente*2))
  done; log "$nom: OK"; }
# attendre la fin de la calibration (même base)
while pgrep -f sn_calibrage >/dev/null; do log "calibration en cours — attente 120s"; sleep 120; done
log "=== collecte 2020-2026 (garde-fou: ${MIN_GO_LIBRES} Go libres) ==="
for an in $(seq $A -1 $DE); do
  disque_ok || { log "DISQUE < ${MIN_GO_LIBRES} Go — arrêt propre (reprenable)"; exit 2; }
  etape "sonder $an"      uv run ppg-corpus probe      --manifest corpus.yml --from $an --to $an || exit 1
  etape "telecharger $an" uv run ppg-corpus download --manifest corpus.yml --from $an --to $an || exit 1
  log "après $an : $(du -sh "${POLICY_GUIDES_SOURCES:-$HOME/data/policy-guides-sources}/senegal/corpus/official-gazettes" 2>/dev/null | cut -f1) ; libre $(df -h --output=avail / | tail -1 | tr -d ' ')"
done
etape "indexer" uv run ppg-corpus index --manifest corpus.yml
log "=== terminé ==="
