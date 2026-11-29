#!/bin/sh
# Write the first and last commit date of every Vibearium repo to
# _data/dates.json. The refresh-dates workflow runs this once a month. Run it
# by hand too, before a local build, if the dates look stale.
#
# Needs the GitHub CLI (gh). The Actions runner sets GH_TOKEN, so the calls
# are authenticated. The keys are the file names in _vibearium/, which are the
# slugs the pages use to look up their dates.

set -eu

out=_data/dates.json
tmp=$(mktemp)
total=$(ls _vibearium/*.markdown | wc -l)
n=0

printf '{\n' > "$tmp"
for file in _vibearium/*.markdown; do
    n=$((n + 1))
    slug=$(basename "$file" | sed 's/\.markdown$//')
    repo=$(grep '^repo:' "$file" | cut -d' ' -f2)
    first=$(gh api "repos/$repo/commits?per_page=100" --paginate -q '[.[].commit.author.date] | last' | head -c 10)
    last=$(gh api "repos/$repo/commits?per_page=1" -q '.[0].commit.author.date' | head -c 10)
    separator=","
    if [ "$n" -ge "$total" ]; then
        separator=""
    fi
    printf '  "%s": {"first": "%s", "last": "%s"}%s\n' "$slug" "$first" "$last" "$separator" >> "$tmp"
done
printf '}\n' >> "$tmp"

if [ -f "$out" ] && cmp -s "$tmp" "$out"; then
    rm "$tmp"
    echo "dates unchanged"
else
    mv "$tmp" "$out"
    echo "wrote $out"
fi
