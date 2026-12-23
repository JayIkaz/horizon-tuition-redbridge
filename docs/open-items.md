# Open items

Known gaps and deferred work. Remove an item when the release that closes it
ships. Last reviewed 2026-12-23.

## Release standard
- **First pull request.** This repository previously updated only through
  drag-and-drop zip uploads in the GitHub web UI. From this release on,
  changes go through pull requests and the checks in `docs/release-standard.md`
  instead; the old upload method skips those checks and should not be used
  for ordinary changes. A previous upload this way once flattened the folder
  structure and overwrote `CNAME` with HTML, which is exactly what the link
  check now catches automatically.
