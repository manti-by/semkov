# Semkov Gorodok Wiki — Update Log

OKF v0.2 log for the bundle: a flat, date-grouped history of wiki changes,
newest first. One `## YYYY-MM-DD` heading per day, with `* **Creation**:`,
`* **Update**:` and `* **Deprecation**:` entries. Maintained by `/wiki-sync`
(one entry per page write) plus `/wiki-dedup` and `/wiki-archive` (merges and
retirements). Entries are prose; the bold lead word is a convention, not a rule.

## 2026-12-29

- **Creation**: [Translation Review and Fixes](pages/2026-12-29-translation-review-fixes.md) — Reviewed and fixed Polish, Belarusian, English and Russian UI catalogs, JSON translation data and Wagtail page content, and localized the 404, 500 and search templates.

## 2026-12-28

- **Creation**: [Multilingual Content and Language Switcher](pages/2026-12-28-multilingual-translations-language-switcher.md) — Added Belarusian, Polish and English translations with Russian as the default source language, covering Wagtail pages, UI catalogs, scraped JSON data and a compact gray language switcher.
- **Creation**: [Fix Pytest Collection and Django Settings](pages/2026-12-28-fix-pytest-collection-settings.md) — Restored pytest class collection and the Django test settings flag after a config refactor left the suite collecting nothing and then skipping every test.
