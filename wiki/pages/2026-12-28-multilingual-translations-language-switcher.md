---
type: implementation
title: Multilingual Content and Language Switcher
description: Added Belarusian, Polish and English translations with Russian as the default source language, covering Wagtail pages, UI catalogs, scraped JSON data and a compact gray language switcher.
tags: [i18n, wagtail, translations, django, localization]
generated: { by: opencode/deepseek-v4.1-flash-free, at: "2026-12-28T20:39:53Z" }
status: stable
resolution: resolved
date: 2026-12-28
session_id: ses_d41f16939ffeQ0lBd2KeRBmDIS
services: [django, wagtail]
branch: "master"
tickets: []
related: []
---

# Multilingual Content and Language Switcher

## Overview

The site now supports Belarusian (`be`), Polish (`pl`), Russian (`ru`) and English (`en`) with Russian as the default and source language because scraped content and data files are authored in Russian. UI strings, Wagtail page content, scraped transport/position data and page routing all localize while preserving the existing URLs and Russian source files. A minimal gray language selector was added to the header and homepage.

## Step 1 — Configure languages and the switcher

**File:** `semkov/settings/base.py:142`

Russian is the default language and is listed first. Wagtail content localization uses the same language list:

```python
LANGUAGE_CODE = "ru"

LANGUAGES = [("ru", _("Russian")), ("be", _("Belarusian")), ("pl", _("Polish")), ("en", _("English"))]

WAGTAIL_I18N_ENABLED = True
WAGTAIL_CONTENT_LANGUAGES = LANGUAGES
```

**Files:** `semkov/urls.py`, `semkov/templates/tags/language_switcher.html`, `semkov/templates/tags/header.html`, `semkov/templates/home/homepage_model.html`

Added the `i18n/set-language/` endpoint backed by Django's `set_language`, a POST language selector with CSRF token and `next`, and included it in desktop/mobile headers and the homepage.

**File:** `semkov/static/css/index.css`

The selector is styled as nearly invisible plain gray text with a native arrow and no border, background or focus outline:

```css
.language-switcher select {
  color: #808080;
  background-color: transparent;
  border: 0;
  box-shadow: none;
}
.language-switcher select:hover,
.language-switcher select:focus {
  color: #5C5C5C;
}
```

**File:** `semkov/apps/core/middleware/language.py`

The cookie-aware middleware validates the selected language against `settings.LANGUAGES`, defaults to `settings.LANGUAGE_CODE` (`ru`), keeps `/django/` in English, and no longer deactivates translation before the response is rendered so `Content-Language` remains correct.

## Step 2 — Translate UI catalogs and Wagtail pages

**Files:** `semkov/locale/{be,pl,ru,en}/LC_MESSAGES/django.po`

Added/updated UI translations and compiled `.mo` files. Fixed the Russian catalog header and plural rules, corrected language labels, and added gettext entries for schedule/position table headers defined in `data_tags.py`.

**File:** `semkov/apps/core/templatetags/core_tags.py:37`

The main menu now follows the active locale:

```python
index = Page.objects.get(slug="index").localized
```

Local DB migration of content:

- Created Wagtail locales `be`, `pl`, `en`.
- Copied the Russian page tree with `copy_for_translation` and translated all page fields (`title`, `seo_title`, `search_description`, `menu_title`, `homepage_title`, `text`, `excerpt`, `map`, tags).
- Preserved published/draft state: `news`, `forum` and `ads` remain unpublished in translations.
- Kept the Russian page as the site root and Russian locale as source.

**Files:** `semkov/api/views.py`, `semkov/apps/search/views.py`, `semkov/apps/core/management/commands/update_positions.py`, `semkov/apps/core/management/commands/update_transport.py`

Scoped ads lookup and scraper page updates to `settings.LANGUAGE_CODE` (`ru`) to avoid `MultipleObjectsReturned` after translation copies were created and to keep scrapers from modifying translated pages. Search results are filtered to the active language.

## Step 3 — Translate scraped JSON data while keeping Russian source files

**Files:** `data/arrival.json`, `data/departure.json`, `data/position.json`

The scraped Russian files remain the source of truth and are not duplicated or rewritten.

**Files:** `semkov/translations/be.json`, `semkov/translations/pl.json`, `semkov/translations/en.json`

Added tracked translation catalogs keyed by exact Russian source strings, with sections `arrival`, `departure`, and `position`. Russian content is left to fall back to the source files.

**Files:** `semkov/settings/base.py:223`, `semkov/apps/core/templatetags/data_tags.py`

Added `DATA_TRANSLATIONS_DIR = PROJECT_DIR / "translations"` and recursive translation with Russian fallback:

```python
def translate_data(value, translations):
    if isinstance(value, str):
        return translations.get(value, value)
    if isinstance(value, list):
        return [translate_data(item, translations) for item in value]
    if isinstance(value, dict):
        return {key: translate_data(item, translations) for key, item in value.items()}
    return value
```

`schedule()` loads the `arrival` and `departure` catalogs; `position()` loads the `position` catalog. New Russian strings not yet in a catalog render in Russian until translated. All 11 arrival routes, 9 departure routes and 42 position strings (titles, names, schedules, responsibilities) are covered for `be`, `pl`, and `en`.

## Test Results

- `.venv/bin/python -m pytest -q` — `4 passed`.
- Verified default request without cookie returns Russian and `django_language` cookies switch `/`, `/pages/`, `/pages/history/`, `/pages/infrastructure/`, `/pages/minsk-semkov-gorodok/` and `/pages/ispolkom/` into `ru`, `be`, `pl`, and `en`.
- Verified schedule/position pages contain translated route names, headers, job titles, names and responsibilities in all four languages.
- Verified translation catalogs cover all unique source strings with no missing or extra entries.

## Follow-ups

- New scraped route/position strings will render in Russian until added to `semkov/translations/{be,pl,en}.json`.
- The existing `data/` directory is gitignored; translation catalogs intentionally live under tracked `semkov/translations/`.
- The local DB page translations were applied directly to the local PostgreSQL database and are not part of a migration.

## References

- **Files:** `semkov/settings/base.py`, `semkov/apps/core/templatetags/data_tags.py`, `semkov/translations/be.json`, `semkov/translations/pl.json`, `semkov/translations/en.json`
- **Commands:** `.venv/bin/python manage.py compilemessages -l ru -l be -l pl -l en`, `.venv/bin/python -m pytest -q`
