# Working rules for this repository
- Follow `docs/release-standard.md` for every change.
- `main` is the production branch. GitHub Pages deploys it automatically;
  there is no separate deploy step. All changes reach it through a
  squash-merged pull request.
- No AI attribution lines, co-author trailers or session links in commits or
  pull request descriptions.
- This is a plain static site: no package manager, no build step, no
  framework. Keep it that way unless the owner agrees otherwise.
- Known gaps go in `docs/open-items.md`.
