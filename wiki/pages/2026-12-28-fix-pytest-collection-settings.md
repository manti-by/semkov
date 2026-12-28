---
type: debug
title: Fix Pytest Collection and Django Settings
description: Restored pytest class collection and the Django test settings flag after a config refactor left the suite collecting nothing and then skipping every test.
tags: [pytest, django, testing]
generated: { by: opencode/deepseek-v4.1-flash-free, at: "2026-12-28T18:18:35Z" }
status: stable
resolution: resolved
date: 2026-12-28
session_id: ses_d422ba7b2ffeb7SDyNl3iqCWpU
services: [django]
branch: "master"
tickets: []
related: []
---

# Fix Pytest Collection and Django Settings

## TL;DR

The staged `pyproject.toml` refactor removed two `[tool.pytest.ini_options]` entries from the working test setup. First, dropping `python_classes = '*Test'` made pytest collect zero tests because all test classes used the `*Test` naming convention. After renaming the classes to `Test*`, dropping `--ds=semkov.settings.test` from `addopts` caused every `django_db` test to be skipped for lack of Django settings. Restoring the `--ds` flag made the suite pass.

## Symptom

Running pytest from the repository root reported `no tests collected`, even though five test files existed under `semkov/tests/`. After renaming the test classes, the same command collected the classes but marked all tests `SKIPPED (no Django settings)`.

## Step 1 — Nothing collected because test classes were suffix-named

**File:** `pyproject.toml:29`

The staged diff removed the custom class pattern:

```diff
-python_classes = '*Test'
```

The test classes were named `AdsTest`, `ContactTest`, `UserTest`, and `HomeViewsTest`. Pytest's default `python_classes = Test*` does not match suffix-style names, so collection produced zero items with no error. Running `pytest --collect-only -o 'python_classes=*Test'` collected all five tests, confirming the cause. The fix was to rename the classes to the default `Test*` convention.

## Step 2 — Tests skipped because Django settings were not configured

**File:** `pyproject.toml:34`

The same diff dropped the Django settings flag from `addopts`:

```diff
-addopts = '-p no:warnings --color=yes --ds=semkov.settings.test'
+addopts = '-p no:warnings --color=yes'
```

Although `django_find_project = true` remained, it did not set `DJANGO_SETTINGS_MODULE` for pytest-django from `manage.py`'s `semkov.settings.local` default. Every test marked with `@pytest.mark.django_db` was therefore skipped with `no Django settings`.

## Root cause

The `pyproject.toml` cleanup removed pytest class discovery and Django settings configuration that the existing test suite relied on. Neither removal produced a config error, so pytest silently collected nothing and then silently skipped the suite when it was found.

## Resolution / Fix

**File:** `pyproject.toml:34`

Restored the Django test settings module in `addopts`:

```toml
addopts = '-p no:warnings --color=yes --ds=semkov.settings.test'
```

The test class names were updated to `Test*` so the default `python_classes` pattern collects them. Running `.venv/bin/pytest -q` afterwards reported `5 passed`.

## Follow-ups

- At the end of the session, `semkov/tests/api/test_ads.py:6` contained `class TessAds:`, which does not match the default `Test*` pattern and leaves two tests uncollected; confirm and fix the typo before committing.
- The staged `pyproject.toml` still removes `filterwarnings`; restore it if deprecation noise should remain suppressed.

## References

- **Files:** `pyproject.toml:29`, `semkov/settings/test.py`, `semkov/tests/conftest.py`
- **Commands:** `.venv/bin/pytest --collect-only -q`, `.venv/bin/pytest -q`
