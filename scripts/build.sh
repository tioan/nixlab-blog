#!/bin/sh
# Builds both languages into _site/ (English at the root, German in _site/de)
# and gives the feeds short names. Needs zensical on the PATH, or run it as
#   uvx --from zensical==0.1.6 sh scripts/build.sh
# (CI installs the pinned version with pip).
set -eu
cd "$(dirname "$0")/.."
sh scripts/leak-check.sh
# Each language ships its own copy of the reading aid (docs_dir is per
# language); they must stay identical.
for f in javascripts/reading-aid.js stylesheets/reading-aid.css; do
  cmp -s "en/assets/$f" "de/assets/$f" || { echo "en/de copies of $f differ" >&2; exit 1; }
done
# English owns the root, so it is built first; German goes to _site/de.
zensical build --clean -f zensical.en.toml
zensical build --clean -f zensical.de.toml
python3 scripts/rename-feeds.py _site
python3 scripts/rename-feeds.py _site/de
