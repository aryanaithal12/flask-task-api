#!/usr/bin/env bash
set -euo pipefail

API_URL="${1:-http://localhost:5000}"

curl -fsS "$API_URL/health" | tee /tmp/health.json
curl -fsS -X POST "$API_URL/api/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Smoke test task", "status": "todo"}' | tee /tmp/create.json
curl -fsS "$API_URL/api/tasks" | tee /tmp/list.json

echo "Smoke test passed against $API_URL"
