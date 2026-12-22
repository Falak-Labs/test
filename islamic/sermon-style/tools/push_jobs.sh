#!/bin/bash
# Push the packed render jobs (tools/pack_job.py) to the orphan branch isl-jobs of Falak-Labs/test: one commit, replaced
# every time, so the repository does not grow.  usage: tools/push_jobs.sh [jobs dir]
set -e
J=${1:-/home/claude/build/jobs}
rm -rf /tmp/isl-jobs && mkdir /tmp/isl-jobs && cd /tmp/isl-jobs
git init -q && git checkout -q --orphan isl-jobs
cp -r "$J/jobs" .
git add . && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "render jobs $(date -u +%Y-%m-%dT%H:%MZ)"
git remote add origin "$(git -C /home/claude/test remote get-url origin)"
git push -q --force origin isl-jobs
echo "pushed: $(ls jobs | tr '\n' ' ')"
