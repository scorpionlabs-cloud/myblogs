# LinkedIn Articles on GitHub Pages

A lightweight GitHub Pages site for publishing your LinkedIn blogs/articles as a clean public portfolio.

## What this does

- Builds a static GitHub Pages site from `data/posts.json`
- Supports manual import from a CSV link list or LinkedIn data export files
- Avoids scraping LinkedIn behind login or violating platform access rules
- Publishes automatically with GitHub Actions

## Quick start

```bash
python3 scripts/import_linkedin.py --csv linkedin_articles.csv --out data/posts.json
python3 scripts/build.py
python3 -m http.server 8000 --directory public
```

Open: http://localhost:8000

## CSV format

Create `linkedin_articles.csv` like this:

```csv
title,url,date,summary,tags
My Architecture Notes,https://www.linkedin.com/pulse/example,2026-06-01,A short summary,"architecture,cloud"
```

Required fields: `title`, `url`.
Optional fields: `date`, `summary`, `tags`.

## Publish to GitHub Pages

1. Create a GitHub repository.
2. Push this project to the repo.
3. In GitHub, go to **Settings → Pages**.
4. Under **Build and deployment**, choose **GitHub Actions**.
5. Push to `main`; the workflow deploys `public/` to GitHub Pages.

GitHub Pages supports publishing from a branch or through GitHub Actions, and this project uses the Actions approach.

## LinkedIn export workflow

LinkedIn data exports may contain CSV/JSON files depending on account settings and export type. The safest workflow is:

1. Export your data from LinkedIn settings.
2. Create a CSV of the articles/posts you want public.
3. Run `scripts/import_linkedin.py`.
4. Commit `data/posts.json` and push.

Do not put private LinkedIn export files, email addresses, connection data, or analytics into a public repository.
