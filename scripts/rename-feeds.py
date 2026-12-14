#!/usr/bin/env python3
"""Give the feeds short names after the build.

Zensical's rss plugin writes feed_rss_created.xml and friends and has no
setting for the file names. This renames the files of one built site
(argument: its site directory) and rewrites every reference to them in the
HTML pages, the feeds and the feed stylesheet, so links, autodiscovery and
the feeds' own self links stay consistent:

    feed_rss_created.xml   -> feed.xml
    feed_rss_updated.xml   -> feed-updated.xml
    feed_json_created.json -> feed.json
    feed_json_updated.json -> feed-updated.json

Checked with Zensical 0.1.6. If a later version changes the names, the
script fails instead of publishing the old ones.
"""
import pathlib
import sys

NAMES = {
    "feed_rss_created.xml": "feed.xml",
    "feed_rss_updated.xml": "feed-updated.xml",
    "feed_json_created.json": "feed.json",
    "feed_json_updated.json": "feed-updated.json",
}
TEXT = {".html", ".xml", ".json", ".xsl"}

site = pathlib.Path(sys.argv[1])
for old in NAMES:
    if not (site / old).is_file():
        sys.exit(f"{site / old}: not found - did Zensical change its feed names?")

for path in site.rglob("*"):
    if path.is_file() and path.suffix in TEXT:
        text = path.read_text(encoding="utf-8")
        new = text
        for old, short in NAMES.items():
            new = new.replace(old, short)
        if new != text:
            path.write_text(new, encoding="utf-8")

for old, short in NAMES.items():
    (site / old).rename(site / short)
