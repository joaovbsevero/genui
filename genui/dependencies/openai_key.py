from agents import set_default_openai_key

from ..settings import Settings


def set_openai_key(settings: Settings):
    set_default_openai_key(settings.OPENAI_KEY)
