#!/bin/bash
S=/tmp/claude-0/-home-claude-learnwithanil/2ff58726-ee09-5dea-b8f0-be034eceebd4/scratchpad
R=/home/claude/learnwithanil
while kill -0 12045 2>/dev/null || [ ! -f $S/built3.ok ]; do sleep 3; if ! kill -0 20225 2>/dev/null && [ ! -f $S/built3.ok ]; then echo "BUILD 3 FAILED"; tail -5 $S/chain3.log; exit 1; fi; done
echo "smoke 3 starts $(date +%T)"
cd $S/wt3 && python3 test/smoke.py > $S/smoke3.log 2>&1
if ! grep -q "ERRORS: none" $S/smoke3.log; then echo "SMOKE 3 NOT CLEAN"; tail -20 $S/smoke3.log; exit 1; fi
echo "smoke 3 clean $(date +%T)"
if [ -f $S/hold3 ]; then echo "HELD by hold3"; exit 9; fi
BASE=$(grep -o "PUSHED [0-9a-f]*" $S/pub2.log | cut -d' ' -f2); [ -n "$BASE" ] || { echo "publish 2 did not push"; exit 8; }
cd $R || exit 1
git fetch -q origin main; if [ "$(git rev-parse origin/main)" != "$(git rev-parse $BASE)" ]; then echo "UPSTREAM MOVED: $(git log --oneline -3 origin/main)"; exit 2; fi
[ "$(git rev-parse HEAD)" = "$(git rev-parse $BASE)" ] || { echo "HEAD not at base"; exit 6; }
git cherry-pick $(cat $S/src3.txt) >/dev/null || { echo "CHERRY-PICK FAILED"; exit 7; }
find docs -mindepth 1 -maxdepth 1 ! -name CNAME -exec rm -rf {} + && cp -a $S/wt3/dist/site/. docs/ || exit 3
git add -A docs; echo "files in docs: $(git diff --cached --name-only | wc -l)"
git commit -q -F - <<'M' || exit 4
Publish: ChatGPT traffic 2026-12-21 (four RRB NTPC shifts and UGC NET Paper 1 of 2016)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HpGfcYcPmM4KBfz88CNkBv
M
git fetch -q origin main; if [ "$(git rev-parse origin/main)" != "$(git rev-parse $BASE)" ]; then echo "UPSTREAM MOVED before push"; exit 5; fi
git push -q origin HEAD:main && echo "PUSHED $(git rev-parse --short=11 HEAD) source $(git rev-parse --short=11 HEAD~1) at $(date +%T)"
