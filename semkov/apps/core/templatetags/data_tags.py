import json

from django import template
from django.conf import settings
from django.utils.translation import get_language
from django.utils.translation import gettext_lazy as _


register = template.Library()


def load_json(path):
    with open(path, encoding="utf-8") as file:
        return json.loads(file.read())


def load_translations(name):
    locale = get_language()
    path = settings.DATA_TRANSLATIONS_DIR / f"{locale}.json"
    if not path.is_file():
        return {}
    return load_json(path).get(name, {})


def translate_data(value, translations):
    if isinstance(value, str):
        return translations.get(value, value)
    if isinstance(value, list):
        return [translate_data(item, translations) for item in value]
    if isinstance(value, dict):
        return {key: translate_data(item, translations) for key, item in value.items()}
    return value


@register.inclusion_tag("tags/schedule.html")
def schedule():
    headers = [_("Time"), _("No."), _("Route"), _("Days of the week")]
    arrival = translate_data(load_json(settings.ARRIVAL_FILE_PATH), load_translations("arrival"))
    departure = translate_data(load_json(settings.DEPARTURE_FILE_PATH), load_translations("departure"))
    return {
        "headers": headers,
        "days": range(1, 8),
        "arrival": arrival.values(),
        "departure": departure.values(),
    }


@register.inclusion_tag("tags/position.html")
def position():
    headers = [_("Position"), _("Full name"), _("Phone"), _("Office hours"), _("Issues considered")]
    items = translate_data(load_json(settings.POSITION_FILE_PATH), load_translations("position"))
    return {"headers": headers, "items": items}
