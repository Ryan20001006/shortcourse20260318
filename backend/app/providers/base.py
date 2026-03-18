from abc import ABC, abstractmethod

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


class StraitWatchProvider(ABC):
    @abstractmethod
    def get_health(self) -> HealthResponse: ...

    @abstractmethod
    def get_status(self) -> StatusBanner: ...

    @abstractmethod
    def get_ticker(self) -> TickerResponse: ...

    @abstractmethod
    def get_kpis(self) -> KpiResponse: ...

    @abstractmethod
    def get_map_incidents(self) -> MapIncidentsResponse: ...

    @abstractmethod
    def get_map_routes(self) -> MapRoutesResponse: ...

    @abstractmethod
    def get_news(self, category: NewsCategory, limit: int) -> NewsResponse: ...

    @abstractmethod
    def get_movers(self) -> MoversResponse: ...

    @abstractmethod
    def get_minerals_exposure(self) -> MineralsExposureResponse: ...

    @abstractmethod
    def get_sources(self) -> SourcesResponse: ...

    @abstractmethod
    def get_timeline(self) -> TimelineResponse: ...

