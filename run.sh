#!/usr/bin/env bash
# Gera o build offline, sobe o preview e roda os testes de navegador.
# Uso: e2e/run.sh [teste.py ...]   (sem argumentos: todos)
set -euo pipefail
cd "$(dirname "$0")/.."
VITE_AUTH=off npx vite build --outDir dist-e2e >/dev/null
npx vite preview --outDir dist-e2e --port "${PM_PORT:-4173}" --strictPort >/dev/null 2>&1 &
srv=$!; trap 'kill $srv' EXIT
for i in $(seq 1 30); do curl -sf "http://localhost:${PM_PORT:-4173}/" >/dev/null && break; sleep 0.3; done
export PM_URL="http://localhost:${PM_PORT:-4173}"
cd e2e; rc=0
for t in ${@:-smoke.py onboarding.py wizard.py flow.py}; do echo "== $t"; python3 "$t" || rc=1; done
exit $rc
