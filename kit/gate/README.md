# Quality gate for finished Shorts (growth lead, Dec 23 2026)

`gate.py` checks a finished vertical video BEFORE it is queued or uploaded: size, length band per project and kind,
loudness, silent start, a real first frame, movement in the first 2 seconds, a static ending card, the title (never a
file name), hashtags, and tashkeel in an Arabic voice script. It writes `<video>.gate.jpg` (8 frames with the phone safe
box in yellow) for the run to LOOK at, and ends with `GATE: PASS` or `GATE: FAIL (...)`.

    python3 -I kit/gate/gate.py VIDEO.mp4 --project build-it|dark|yallah --lang en|ar|ma|pa --kind why|whatif|chat|rule|jinn|phrase|wheel --title "..."

The same file lives at /mnt/project-files/growth/tools/gate.py; a sandbox without that folder can fetch this copy from
raw.githubusercontent.com/Falak-Labs/test/main/kit/gate/gate.py. Rules and bands follow /mnt/project-files/growth/playbook/.
