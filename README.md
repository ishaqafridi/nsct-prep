# NSCT Prep Pakistan

Free study site for HEC's National Skill Competency Test (NSCT) 2027: the official format explained,
ten core course guides, 160 original practice questions, mock tests and a Part B prompt-writing guide.

Independent project, not affiliated with the Higher Education Commission.

## Edit and build

| Path | Purpose |
|---|---|
| `content/` | Page text (Markdown) |
| `data/questions.json` | Question bank |
| `static/` | Styles and app code |
| `build.py` | Generates `docs/` (never edit `docs/` by hand) |

    pip install markdown==3.7
    python3 build.py                              # GitHub Pages address
    python3 build.py --base https://example.com   # custom domain; also writes docs/CNAME

Change `UPDATED` in `build.py` when the content is revised.

## Hosting

GitHub Pages serves `main` / `docs`. Railway reads `Staticfile`, which points it to `docs`. For any other host, build with that host's `--base` address and
upload the contents of `docs/` to the web root. `ads.txt` only works from the root of a domain.
