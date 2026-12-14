#!/bin/sh
# Builds both languages into _site/ (English at the root, German in _site/de)
# and gives the feeds short names. Needs zensical on the PATH, or run it as
#   uvx --from zensical==0.1.6 sh scripts/build.sh
# (CI installs the pinned version with pip).
set -eu
cd "$(dirname "$0")/.."
sh scripts/leak-check.sh
# English owns the root, so it is built first; German goes to _site/de.
zensical build --clean -f zensical.en.toml
zensical build --clean -f zensical.de.toml
python3 scripts/rename-feeds.py _site
python3 scripts/rename-feeds.py _site/de
