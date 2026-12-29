---
okf_version: "0.2"
---

# Semkov Gorodok Wiki — Index

OKF v0.2 knowledge bundle for the Semkov Gorodok project - one concept per session page
(a debugging chase, investigation, code review, or set of changes). See [README.md](README.md)
for conventions and [TEMPLATE.md](TEMPLATE.md) for the page template. New pages are created
or updated on demand with `/wiki-sync`; the plugin only scaffolds the wiki.

# Pages

_Newest first. Format: `- [Title](pages/<filename>.md) — <description> (<date>)`._

- [Translation Review and Fixes](pages/2026-12-29-translation-review-fixes.md) — Reviewed and fixed Polish, Belarusian, English and Russian UI catalogs, JSON translation data and Wagtail page content, and localized the 404, 500 and search templates. (2026-12-29)
- [Multilingual Content and Language Switcher](pages/2026-12-28-multilingual-translations-language-switcher.md) — Added Belarusian, Polish and English translations with Russian as the default source language, covering Wagtail pages, UI catalogs, scraped JSON data and a compact gray language switcher. (2026-12-28)
- [Fix Pytest Collection and Django Settings](pages/2026-12-28-fix-pytest-collection-settings.md) — Restored pytest class collection and the Django test settings flag after a config refactor left the suite collecting nothing and then skipping every test. (2026-12-28)

# By topic

_Optional: cluster pages by subject matter here, largest cluster first. Maintained by `/wiki-consistency`._
