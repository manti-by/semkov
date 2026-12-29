---
type: implementation
title: Translation Review and Fixes
description: Reviewed and fixed Polish, Belarusian, English and Russian UI catalogs, JSON translation data and Wagtail page content, and localized the 404, 500 and search templates.
tags: [i18n, translations, wagtail, django, localization, review]
generated: { by: opencode/deepseek-v4.1-flash-free, at: "2026-12-29T09:44:40Z" }
status: stable
resolution: resolved
date: 2026-12-29
session_id: ses_d414eac1affeinK07AnTGtoIC0
services: [django, wagtail]
branch: "master"
tickets: []
related: [pages/2026-12-28-multilingual-translations-language-switcher]
---

# Translation Review and Fixes

## Overview

Audited the multilingual work introduced in [Multilingual Content and Language Switcher](/pages/2026-12-28-multilingual-translations-language-switcher.md): Polish, Belarusian and English translations plus the Russian default. Reviewed all four UI message catalogs, the JSON data catalogs, and the Wagtail page tree in the local PostgreSQL database. Data coverage was complete; the review fixed wording errors, broken/untranslated templates and several page-content issues. All changes remain uncommitted.

## Step 1 — Fix UI message catalogs

**Files:** `semkov/locale/{be,pl,ru,en}/LC_MESSAGES/django.po`

- **be**: `Add new advertisement` — `Дадаць новае аб'яву` → `Дадаць новую аб'яву`; `Positions update error` → `Памылка абнаўлення пасад` (matches `Position` → `Пасада`).
- **pl**: `Positions update error` → `Błąd aktualizacji stanowisk`; `Feedback` → `Napisz do nas` (contact form, not `Opinie`); `Can't find user…` now says `danych logowania`.
- **ru**: `Successfully logged out` was a copy-paste of the login message — fixed to `Выход произведен успешно`; `Home` `Домашняя` → `Главная`.
- **en**: header was `fuzzy` with empty `Language:` — fixed to `Language: en`. Empty `msgstr` entries are intentional: the msgids are English and gettext falls back to them.
- Added the seven new msgids for `404.html`, `500.html` and `search/search.html` to all four catalogs (`Search`, `Previous`, `Next`, `No results found`, `Page not found`, the 404 apology, `Internal server error`, the 500 apology).

## Step 2 — Fix JSON translation data

**Files:** `semkov/translations/{be,pl,en}.json`

Coverage was already complete: 11 arrival routes, 9 departure routes and 42 position strings per language. Times, phone numbers, JSON keys and similar non-translatable values correctly fall through untranslated.

- **pl**: `Dienis` → `Denis`; `dopochowanie` → `dopochówek`; `Опоп` expanded to `Punkt publiczny ochrony porządku publicznego (OPOP)`.
- **be**: `Опоп` → `Грамадскі пункт аховы правапарадку`.
- **en**: `railway station Belarus` → `Belarus railway station` (3 occurrences); `Опоп` → `Public order protection point (OPOP)`.

## Step 3 — Correct Wagtail page content in local Postgres

**Database:** local PostgreSQL `semkov` DB (Wagtail page rows; not tracked in git)

- **be** `infrastructure`: Russian-derived `мядельскім` → native `мядзельскім` (Мядзел → Мядзель).
- **pl** `infrastructure`: `miadelskim` → `miadzielskim` (Miadzioł); `Z głównych mediów` → `główne sieci komunalne`; Russian `GUO`/`OAO`/`KUP` adapted to `Państwowa placówka oświatowa`/`SP`/`przedsiębiorstwo komunalne`; removed redundant `– podstawowa`.
- **en** `infrastructure`: `Stores of the Minsk RAIPO and private ownership operate` → `Stores run by the Minsk RAIPO and privately owned stores operate`; removed redundant `– primary`.
- **be/pl/en drafts**: `news`, `forum` and `ads` were byte-identical Russian copies — titles, SEO fields, menu/homepage titles, descriptions and body text translated in all three locales.
- Every replacement was asserted by occurrence count before saving; a Cyrillic-residue scan of all `pl`/`en` pages came back clean.

## Step 4 — Localize templates

**File:** `semkov/templates/search/search.html`

The template used `{% trans %}` without `{% load i18n %}`, raising `TemplateSyntaxError: Invalid block tag on line 13: 'trans'`. Added `i18n` to the `{% load %}` tag and wrapped `Search`, title, `Previous`, `Next` and `No results found` in `{% trans %}`.

**Files:** `semkov/templates/404.html`, `semkov/templates/500.html`

Both were hardcoded English with no i18n tags. Added `{% load i18n %}` and translated the heading and apology strings.

**File:** `semkov/templates/emails/email.html`

Hardcoded `<html lang="ru">` changed to `<html lang="{{ LANGUAGE_CODE }}">` with `{% get_current_language as LANGUAGE_CODE %}`.

## Test Results

- `.venv/bin/python manage.py compilemessages -l ru -l be -l pl -l en` — catalogs compiled.
- Gettext resolution verified for the new/fixed strings in all four languages.
- `404.html`, `500.html` and `search/search.html` render in `ru`/`be`/`pl`/`en` with the correct `lang` attribute; `search.html` no longer raises a template error.
- `schedule()` and `position()` template tags render translated headers, routes, positions, names and responsibilities in all four languages.
- `.venv/bin/python -m pytest -q` — `4 passed`.
- JSON catalogs parse cleanly and section counts remain complete.

## Follow-ups

- The Wagtail page translations and corrections live only in the local PostgreSQL database and are not included in a migration or the repository.
- New scraped Russian route/position strings will still render in Russian until added to `semkov/translations/{be,pl,en}.json`.
- Intentionally kept: `ДС` abbreviation across languages, Belarusian `Кіраўнік справамі` (official government form), Polish gendered `Jesteś już zalogowany`, and the untranslated brand `Semkov Gorodok`.

## References

- Related: [Multilingual Content and Language Switcher](/pages/2026-12-28-multilingual-translations-language-switcher.md)
- **Files:** `semkov/locale/{be,pl,ru,en}/LC_MESSAGES/django.po`, `semkov/translations/{be,pl,en}.json`, `semkov/templates/{404.html,500.html,search/search.html,emails/email.html}`
- **Commands:** `.venv/bin/python manage.py compilemessages -l ru -l be -l pl -l en`, `.venv/bin/python -m pytest -q`
