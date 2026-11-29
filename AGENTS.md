# Project guidelines

- Write Markdown prose with one sentence per line.
- Prefer community-trusted off-the-shelf tools over custom scripts for non-essential tooling.
- Prefer running local tooling in Docker (over installing globally) when practical, especially for npm-based tools.

## Vibearium cards

The card content lives in `_data/vibearium.yml`: slug, name, url, repo, alt
text, description, and the optional `context` story. The commit dates in
`_data/dates.json` come from GitHub. The `refresh-dates` workflow runs
`scripts/vibearium-dates.sh` on the first day of each month and commits the
result, which makes GitHub Pages rebuild. Do not hand-edit that file.

When you add a tool, ask Patrick for the story first: what annoyed him, what
the tool does, and how it came to be. Do not invent the context. Paste his
answer verbatim into the `context` field. Do not rewrite, shorten or tidy it.
Leave the `context` field empty when he has nothing to tell. Each tool also
needs a drawing, see `sketches/README.md`.