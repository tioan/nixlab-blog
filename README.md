# nixlab-blog

Articles from a NixOS/OpenTofu homelab, built with [Zensical](https://zensical.org/docs/setup/blog/) and published on GitHub Pages. English is at the root, German under `/de/`. The reference documentation lives in a separate repository: https://github.com/tioan/nixlab-docs

## Layout

- `en/`, `de/`: pages and posts per language (`posts/<date>-<slug>.md`, authors in `.authors.yml`; `index.md` is the blog itself).
- `zensical.en.toml`, `zensical.de.toml`: one Zensical project per language.
- `scripts/build.sh`: leak check, build of both languages, short feed names.
- `scripts/leak-check.sh`, `scripts/ip-check.py`: fail on any IP address, MAC address or disk name that is not an example value. The same check runs in CI.
- `.github/workflows/pages.yml`: build and deploy (manual trigger until Pages is enabled).

## Writing a post

1. Add `en/posts/<date>-<slug>.md` and the German counterpart `de/posts/<date>-<slug>.md` with the same slug.
2. Use example values only: `.example` domains (RFC 2606), IPv4 from RFC 5737, IPv6 from RFC 3849, MACs from `00:00:5E:00:53:xx` (RFC 7042). No secrets.
3. Run `sh scripts/leak-check.sh`.
4. Preview: `uvx zensical==0.1.6 serve -f zensical.en.toml`.

Posts are drafted in the private nixlab repository, checked there against the real values and published here only after approval.

## Categories and tags

Categories and tags come from fixed lists (`categories_allowed`, `tags_allowed` in both `zensical.*.toml`): a typo fails the build, a new one is added there first. Categories are translated, tags (product names) are the same in both languages.

## Feeds

One feed set per language (RSS 2.0 and JSON Feed, posts only): `/feed.xml` for English and `/de/feed.xml` for German, JSON Feed as `feed.json`. `feed-updated.xml` and `feed-updated.json` list changed posts. Zensical names the files `feed_rss_created.xml` and so on and has no setting for it; `scripts/rename-feeds.py` renames them after the build.

## License

MIT, see `LICENSE`.

---

**Deutsch**

Artikel aus einem NixOS/OpenTofu-Homelab, gebaut mit [Zensical](https://zensical.org/docs/setup/blog/) und veröffentlicht auf GitHub Pages. Englisch liegt im Wurzelverzeichnis, Deutsch unter `/de/`. Die Referenzdokumentation ist ein eigenes Repository: https://github.com/tioan/nixlab-docs

## Aufbau

- `en/`, `de/`: Seiten und Posts je Sprache (`posts/<Datum>-<Slug>.md`, Autoren in `.authors.yml`; `index.md` ist der Blog selbst).
- `zensical.en.toml`, `zensical.de.toml`: ein Zensical-Projekt je Sprache.
- `scripts/build.sh`: Leak-Check, Build beider Sprachen, kurze Feed-Namen.
- `scripts/leak-check.sh`, `scripts/ip-check.py`: schlagen bei jeder IP-Adresse, MAC-Adresse oder Platten-ID fehl, die kein Beispielwert ist. Dieselbe Prüfung läuft in der CI.
- `.github/workflows/pages.yml`: Bauen und Veröffentlichen (manueller Start, bis Pages aktiviert ist).

## Einen Post schreiben

1. `en/posts/<Datum>-<Slug>.md` und das deutsche Gegenstück `de/posts/<Datum>-<Slug>.md` mit gleichem Slug anlegen.
2. Nur Beispielwerte: `.example`-Domains (RFC 2606), IPv4 aus RFC 5737, IPv6 aus RFC 3849, MACs aus `00:00:5E:00:53:xx` (RFC 7042). Keine Secrets.
3. `sh scripts/leak-check.sh` ausführen.
4. Vorschau: `uvx zensical==0.1.6 serve -f zensical.en.toml`.

Posts entstehen im privaten nixlab-Repository, werden dort gegen die echten Werte geprüft und erst nach Freigabe hier veröffentlicht.

## Kategorien und Tags

Kategorien und Tags kommen aus festen Listen (`categories_allowed`, `tags_allowed` in beiden `zensical.*.toml`): Ein Tippfehler lässt den Build fehlschlagen, eine neue Kategorie oder ein neuer Tag wird zuerst dort ergänzt. Kategorien sind übersetzt, Tags (Produktnamen) sind in beiden Sprachen gleich.

## Feeds

Je Sprache ein eigener Feed (RSS 2.0 und JSON Feed, nur Posts): `/feed.xml` für Englisch und `/de/feed.xml` für Deutsch, JSON Feed als `feed.json`. `feed-updated.xml` und `feed-updated.json` listen geänderte Posts. Zensical nennt die Dateien `feed_rss_created.xml` usw. und bietet dafür keine Einstellung; `scripts/rename-feeds.py` benennt sie nach dem Build um.

## Lizenz

MIT, siehe `LICENSE`.
