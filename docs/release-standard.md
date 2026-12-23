# Release standard

How versions are numbered, recorded, checked and released. Adopted 2026-12-23
and shared by all of the owner's repositories, adapted here for a static site
with no build step. In this repository the production branch is `main`.

## 1. Version numbers
Versions follow the `MAJOR.MINOR.PATCH` format and ordering of Semantic Versioning, with the meaning set for applications rather than libraries.

| Type | When | Example |
|---|---|---|
| Patch | Fixes only, including broken links or typos | 1.3.1 to 1.3.2 |
| Minor | Something visitors would notice: new copy, a new page, a design change | 1.3.2 to 1.4.0 |
| Major | A redesign or a platform move | 1.4.0 to 2.0.0 |

- The largest change in the release decides the type. A minor resets patch to 0. A major resets both.
- A fix is a patch even when visitors notice it.
- "Redesign" means visitors have to relearn the site. A restyled page is a minor. "Platform move" means a change of hosting (for example, away from GitHub Pages) or of how the site is built.
- No visitor-visible effect (documents, tidying, internal scripts) means no version change and no release.
- 0.x means not launched. Launch is 1.0.0.
- A major needs the owner's explicit agreement.

## 2. A released version is permanent
Never move, delete or reuse a published version or tag. Correct a bad release with a new patch. Mark the bad one `[YANKED]` in the changelog and say why.

## 3. The changelog
`CHANGELOG.md` in the repository root is the only source of release notes. GitHub releases are generated from it. It follows Keep a Changelog.

- Newest first, each version headed exactly `## [1.4.0] - YYYY-MM-DD`, with `## [Unreleased]` above them.
- Entries sit under these headings only: `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed`, `### Security`.
- Fixed: the old behaviour was a bug. Changed: the old behaviour was intended.
- Write for visitors, in plain British English. Do not paste commit messages. Claude drafts and the owner approves by merging.
- Comparison links between versions go at the bottom of the file.

## 4. One source for the version
The version lives in the root `package.json`, which exists only to hold it — there is no build step and no dependency on Node otherwise. `version.json` at the site root carries the same number, so the live site can be checked without opening the repository, at `horizontuitionredbridge.co.uk/version.json`. The tag (`v1.4.0`), the GitHub release and both of these files come from the same number, changed together in the same pull request.

## 5. Pull requests
- All changes reach `main` through a pull request: one change each, squash-merged, with branches living days rather than weeks.
- A change that deserves a release carries its version change and changelog entry in the same pull request.
- The description covers: what it does, the release type and reason, decisions made on the owner's behalf, and what was and was not checked.
- No AI attribution lines, co-author trailers or session links.
- Merge only on the owner's "merge" or "merge and deploy".

## 6. Automated checks
Every pull request runs the release check and the link check. The release check rejects:
- a version that skips a number, goes backwards or is already tagged;
- a version with no changelog entry;
- a type that contradicts the entry, such as a patch that lists something under Added.

The link check walks every `.html` file and confirms each relative `href` and `src` resolves to a real file in the repository, and that `CNAME` is still a single plain-text domain and not something else. There is no typecheck, lint, test or build step: the site has no application code to compile.

After a merge, the same checks run on `main`. Only if they pass are the tag and GitHub release published. Never create either by hand. GitHub Pages deploys `main` on its own; there is no separate deploy step to run here.

## 7. Workflow security
- Pin every action to a full commit SHA, with the version in a comment. Dependabot proposes updates.
- The default workflow token is read-only. Only the release job can write.
- No real secrets in checks: this repository holds none.

## 8. Releasing
1. Checks pass.
2. Open the changed pages (plain HTML, so this needs no server beyond opening the files in a browser) at a narrow and a wide window width.
3. The owner says merge.
4. Confirm the live site is showing the change.
5. Confirm the tag and GitHub release exist.

## 9. When a release goes wrong
1. Revert the merge commit on `main` and push the revert. GitHub Pages redeploys the reverted content on its own; unlike the owner's other repositories on Vercel, there is no separate deployment to promote.
2. Put the fix on a branch from `main`, and release it as a patch through the same checks. There is no shortcut for urgent fixes.
3. Add to the link check, or another check, if the kind of break that caused it could be caught automatically.
