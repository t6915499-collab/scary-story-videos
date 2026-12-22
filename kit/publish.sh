#!/bin/bash
# kit/publish.sh VIDEO.mp4 YYYY-MM-DD : puts the video on the "video" branch (which only ever holds the newest one) and prints its public link
set -e; F=$(realpath "$1"); [ $(stat -c %s "$F") -lt 95000000 ] || { echo "over 95 MB: re-encode smaller"; exit 1; }
U=$(git remote get-url origin); T=$(mktemp -d); N="latest-$2.mp4"
git worktree add -q --detach "$T/w"; cd "$T/w"; git checkout -q --orphan "tmp-$$"; git rm -rfq . ; cp "$F" "$N"; git add -f "$N"; git commit -qm "Newest video $2"
git push -q --force origin HEAD:refs/heads/video; S=$(git rev-parse HEAD)
L="https://raw.githubusercontent.com/$(echo "$U" | sed -E 's#.*github.com[/:]##; s#\.git$##')/$S/$N"
for i in 1 2 3 4 5 6; do [ "$(curl -sIL "$L" | grep -i '^content-length' | tail -1 | tr -dc 0-9)" = "$(stat -c %s "$F")" ] && echo "$L" && exit 0; sleep 5; done
echo "link not ready: $L"; exit 1
