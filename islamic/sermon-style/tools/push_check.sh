#!/bin/bash
# Push a vowel-check set (tools/vowel_set.py) to the orphan branch isl-check of Falak-Labs/test: one commit, replaced
# every time, so the repository does not grow.  usage: tools/push_check.sh <set dir> [set name]
set -e
D=$(realpath "$1"); N=${2:-day}
rm -rf /tmp/isl-check && mkdir -p /tmp/isl-check/$N && cd /tmp/isl-check
git init -q && git checkout -q --orphan isl-check
cp -r "$D/clips" "$D/refs.json" $N/
git add . && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "hadith clips $N $(date -u +%Y-%m-%dT%H:%MZ)"
git remote add origin "$(git -C /home/claude/test remote get-url origin)"
for i in 1 2 3; do git push -q --force origin isl-check && ok=1 && break; sleep 5; done
[ -n "$ok" ] || { echo "PUSH FAILED"; exit 1; }
echo "pushed: $N, $(ls $N/clips | wc -l) clips"
