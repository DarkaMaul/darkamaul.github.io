# Alexis Challande

[alexis.challande.eu](https://alexis.challande.eu/) uses Hugo with the Hugo Profile theme pinned in `go.mod`.

Run `hugo server` to preview or `hugo --minify --gc` to build with Hugo Extended 0.158.0 and Go 1.26.1. Pushes to `master` deploy to GitHub Pages. A weekly workflow checks links on the deployed site.

- Edit the introduction, experience, education and contact details in `hugo.yaml`.
- Edit selected work, external writing, publications and disclosures in `data/`. Resource links are pairs of display text and URL. Use the date an advisory was published.
- Add first-party research notes as Markdown files in `content/` with a title, description, date and author.

## Public CV and social preview

Edit the first page in `docs/cv.html`. The second page uses the publication, writing and disclosure data. The social preview uses the existing portrait.

To regenerate both files, install PyYAML and Playwright in a Python environment with Chromium and Open Sans available, then run `python docs/render.py` from the repository root. Check the two-page PDF and the 1200 × 630 image before committing them. Hugo serves the checked-in assets without Python.
