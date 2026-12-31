#!/usr/bin/env bash
# Re-runs the tests and the exhaustive check. Logs are written to logs/.
set -eu -o pipefail
cd "$(dirname "$0")/code"; mkdir -p ../logs
{ date -u +%FT%TZ; python3 --version; } | tee ../logs/environment.txt
python3 -B test_core.py | tee ../logs/test_core.log
python3 -B verify.py | tee ../logs/verify.log
echo "ALL RUNS FINISHED"
