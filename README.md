# The Platform Components' Retail Media Minute

Weekly retail media and platform brief for the KPM product team, live at https://kpm-brief.netlify.app/.

- `data/editions.json`: the full archive. This is the source of truth.
- `build.py`: the page template. It writes `site/index.html` and `site/version.txt`.
- `tools/add_edition.py`: adds one edition from a short draft (`--status` shows what's next), then builds and checks the page.
- `tools/check.js`: validates the built page.
- `skill/SKILL.md`: the weekly workflow, also used as a skill.
- Netlify publishes `site/` on every push to `main`.
