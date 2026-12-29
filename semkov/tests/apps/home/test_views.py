import pytest
from django.conf import settings
from django.urls import reverse


@pytest.mark.django_db
class TestHomeViews:
    def test_index(self, client):
        response = client.get("/")
        assert response.status_code == 200

    def test_language_switch(self, client):
        response = client.post(reverse("set_language"), {"language": "pl", "next": "/"})
        assert response.status_code == 302
        assert response.cookies[settings.LANGUAGE_COOKIE_NAME].value == "pl"

        response = client.get("/")
        assert response.status_code == 200
        assert 'lang="pl"' in response.content.decode()
