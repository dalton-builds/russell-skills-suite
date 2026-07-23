#!/usr/bin/env bash
# CCP batch pass — runs the RELIEF gate across every artifact and prints the
# phase matrix. Exit 1 if any artifact falls below PROTOTYPE-ONLY or carries
# advisories (CCP holds advisories blocking even though the validator warns).
set -uo pipefail
V="${VALIDATOR:-/home/claude/relief-validator/relief_validate.py}"
FAIL=0
printf "%-42s %-16s %-9s %-11s\n" "ARTIFACT" "VERDICT" "BLOCKING" "ADVISORIES"
printf '%.0s-' {1..80}; echo
for f in "$@"; do
  out=$(python3 "$V" "$f" 2>&1)
  verdict=$(echo "$out" | grep -oP 'VERDICT: \K\S+')
  nums=$(echo "$out" | grep -oP 'blocking failures: \K\d+|advisories: \K\d+' | paste -sd' ')
  blocking=$(echo "$nums" | cut -d' ' -f1)
  adv=$(echo "$nums" | cut -d' ' -f2)
  printf "%-42s %-16s %-9s %-11s\n" "$(basename "$f")" "$verdict" "$blocking" "$adv"
  if [ "$blocking" != "0" ] || [ "$adv" != "0" ]; then FAIL=1; fi
done
printf '%.0s-' {1..80}; echo
[ $FAIL -eq 0 ] && echo "CCP BATCH: PASS" || { echo "CCP BATCH: FAIL — fix findings in the artifact, not the log"; exit 1; }
