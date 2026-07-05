#!/usr/bin/env bash
# Acrescenta um evento ao log de atividade da empresa (.company/log/atividade.jsonl).
# Chamado pelos hooks do Claude Code (recebe o JSON do evento no stdin).
# Nunca pode bloquear a sessão: sai sempre com 0.
set -u

EVENTO="${1:-desconhecido}"
DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}/.company/log"
LOG="$DIR/atividade.jsonl"
mkdir -p "$DIR" 2>/dev/null || exit 0

INPUT="$(cat 2>/dev/null || true)"
TS="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

if command -v jq >/dev/null 2>&1 && [ -n "$INPUT" ]; then
  printf '%s' "$INPUT" | jq -c --arg ts "$TS" --arg evento "$EVENTO" \
    '{ts: $ts, evento: $evento, agente: (.agent_type // "coo"), sessao: (.session_id // null)}' \
    >> "$LOG" 2>/dev/null && exit 0
fi

# Fallback sem jq (ou sem stdin): extrai agent_type com sed
AGENTE="$(printf '%s' "$INPUT" | sed -n 's/.*"agent_type"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n1)"
printf '{"ts":"%s","evento":"%s","agente":"%s","sessao":null}\n' "$TS" "$EVENTO" "${AGENTE:-coo}" >> "$LOG" 2>/dev/null

exit 0
