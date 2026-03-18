from app.core.config import settings
from app.providers.base import StraitWatchProvider
from app.providers.mock import MockProvider


def get_provider() -> StraitWatchProvider:
    if settings.data_provider == "mock":
        return MockProvider()
    return MockProvider()

