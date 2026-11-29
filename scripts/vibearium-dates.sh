#!/bin/sh
# Write the first and last commit date of every Vibearium repo to
# _data/dates.json. The refresh-dates workflow runs this once a month. Run it
# by hand too, before a local build, if the dates look stale.
#
# Needs the GitHub CLI (gh). The Actions runner sets GH_TOKEN, so the calls
# are authenticated. The keys are the slugs in _data/vibearium.yml, not the
# repo names, so the page can look up a tool by slug.

set -eu

total=$(grep -c 'repo:' _data/vibearium.yml)
out=_data/dates.json
tmp=$(mktemp)
n=0
slug=""

printf '{\n' > "$tmp"
while read -r line; do
    case "$line" in
        "- slug:"*) slug=${line#"- slug: "} ;;
        "repo:"*)
            repo=${line#"repo: "}
            n=$((n + 1))
            first=$(gh api "repos/$repo/commits?per_page=100" --paginate -q '[.[].commit.author.date] | last' | head -c 10)
            last=$(gh api "repos/$repo/commits?per_page=1" -q '.[0].commit.author.date' | head -c 10)
            separator=","
            if [ "$n" -ge "$total" ]; then
                separator=""
            fi
            printf '  "%s": {"first": "%s", "last": "%s"}%s\n' "$slug" "$first" "$last" "$separator" >> "$tmp"
            ;;
    esac
done < _data/vibearium.yml
printf '}\n' >> "$tmp"

if [ -f "$out" ] && cmp -s "$tmp" "$out"; then
    rm "$tmp"
    echo "dates unchanged"
else
    mv "$tmp" "$out"
    echo "wrote $out"
fi
