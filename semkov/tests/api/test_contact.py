from unittest import mock

import pytest
from django.urls import reverse

from semkov.tests import MockedResponse


@pytest.mark.django_db
class TestContact:
    @mock.patch("semkov.apps.core.services.recaptcha.requests")
    def test_contact(self, requests_mock, client):
        requests_mock.post.return_value = MockedResponse({"success": True})
        response = client.post(
            reverse("api:contact"),
            data={"name": "test", "contact": "test", "message": "test"},
        )
        assert response.status_code == 200
        assert response.json()["status"] == 200
