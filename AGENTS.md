# Project guidelines

- Write Markdown prose with one sentence per line.
- Prefer community-trusted off-the-shelf tools over custom scripts for non-essential tooling.
- Prefer running local tooling in Docker (over installing globally) when practical, especially for npm-based tools.

## Vibearium cards

The tool pages live in `_vibearium/`, one file per tool. The front matter has
the title, the drawing, the coloured version, the alt text, the one-line
summary, the repo, and the url of the tool. The body of the file is the story.
Screenshots are optional: list image paths in a `screenshots` key in the front
matter, and they render full width below the text. The index sorts the cards by
the last commit date, newest first. The commit dates in `_data/dates.json` come
from GitHub. The `refresh-dates` workflow runs `scripts/vibearium-dates.sh` on
the first day of each month and commits the result, which makes GitHub Pages
rebuild. Do not hand-edit that file.

When you add a tool, ask Patrick for the story first: what annoyed him, what
the tool does, and how it came to be. Do not invent the story. Paste his answer
verbatim into the body of the page. Do not rewrite, shorten or tidy it. Write
one sentence per line. Each tool also needs a drawing, see `sketches/README.md`.