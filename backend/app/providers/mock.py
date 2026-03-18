from datetime import datetime

from app.core.config import settings
from app.mock import data
from app.models.schemas import (
    HealthResponse,
    KpiResponse,
    MapIncidentsResponse,
    MapRoutesResponse,
    MineralsExposureResponse,
    MoversResponse,
    NewsCategory,
    NewsResponse,
    SourcesResponse,
    StatusBanner,
    TickerResponse,
    TimelineResponse,
)
from app.providers.base import StraitWatchProvider


class MockProvider(StraitWatchProvider):
    def get_health(self) -> HealthResponse:
        return HealthResponse(
            status="ok",
            environment=settings.app_env,
            provider=settings.data_provider,
            server_time=datetime.now(data.UTC).replace(microsecond=0),
        )

    def get_status(self) -> StatusBanner:
        return StatusBanner.model_validate(data.STATUS)

    def get_ticker(self) -> TickerResponse:
        return TickerResponse.model_validate(data.TICKER)

    def get_kpis(self) -> KpiResponse:
        return KpiResponse.model_validate(data.KPIS)

    def get_map_incidents(self) -> MapIncidentsResponse:
        return MapIncidentsResponse.model_validate(data.MAP_INCIDENTS)

    def get_map_routes(self) -> MapRoutesResponse:
        return MapRoutesResponse.model_validate(data.MAP_ROUTES)

    def get_news(self, category: NewsCategory, limit: int) -> NewsResponse:
        filtered = data.NEWS["items"]
        if category != "all":
            filtered = [item for item in filtered if item["category"] == category]
        return NewsResponse.model_validate(
            {
                "items": filtered[:limit],
                "category": category,
                "last_updated": data.NEWS["last_updated"],
            }
        )

    def get_movers(self) -> MoversResponse:
        return MoversResponse.model_validate(data.MOVERS)

    def get_minerals_exposure(self) -> MineralsExposureResponse:
        return MineralsExposureResponse.model_validate(data.MINERALS)

    def get_sources(self) -> SourcesResponse:
        return SourcesResponse.model_validate(data.SOURCES)

    def get_timeline(self) -> TimelineResponse:
        return TimelineResponse.model_validate(data.TIMELINE)

