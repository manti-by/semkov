import pytest
from django.urls import reverse
from wagtail.models import Locale, Page


@pytest.fixture
def localized_pages(db):
    root = Page.objects.get(depth=1)
    pages = {}
    for language_code, title in [
        ("ru", "Zebratest Russian page"),
        ("be", "Zebratest Belarusian page"),
        ("pl", "Zebratest Polish page"),
    ]:
        locale, _ = Locale.objects.get_or_create(language_code=language_code)
        page = Page(title=title, slug=f"zebratest-{language_code}", locale=locale, live=True)
        root.add_child(instance=page)
        pages[language_code] = page
    return pages


@pytest.mark.django_db
class TestSearchViews:
    def test_search_returns_only_active_language(self, client, localized_pages, settings):
        # The default database search backend requires PostgreSQL/MySQL;
        # the test settings run on SQLite, where Wagtail requires the
        # fallback backend.
        settings.WAGTAILSEARCH_BACKENDS = {"default": {"BACKEND": "wagtail.search.backends.database.fallback"}}
        client.cookies[settings.LANGUAGE_COOKIE_NAME] = "pl"

        response = client.get(reverse("search"), {"query": "Zebratest"})

        assert response.status_code == 200
        content = response.content.decode()
        assert "Zebratest Polish page" in content
        assert "Zebratest Russian page" not in content
        assert "Zebratest Belarusian page" not in content

    def test_search_without_query(self, client, localized_pages):
        response = client.get(reverse("search"))

        assert response.status_code == 200
