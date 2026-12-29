from django.conf import settings
from django.utils import translation


class LocaleMiddleware:
    def __init__(self, get_response):
        """Basic middleware constructor."""
        self.get_response = get_response

    def __call__(self, request):
        if "django" in request.path:
            locale = "en"
        else:
            supported = {code for code, _name in settings.LANGUAGES}
            locale = request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME, settings.LANGUAGE_CODE)
            if locale not in supported:
                locale = settings.LANGUAGE_CODE

        translation.activate(locale)
        request.LANGUAGE_CODE = translation.get_language()

        return self.get_response(request)
