from typing import Annotated

from fastapi import APIRouter, Depends, Query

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
from app.providers.factory import get_provider


router = APIRouter()


def provider_dependency() -> StraitWatchProvider:
    return get_provider()


ProviderDep = Annotated[StraitWatchProvider, Depends(provider_dependency)]


@router.get("/health", response_model=HealthResponse, tags=["meta"])
def health(provider: ProviderDep) -> HealthResponse:
    return provider.get_health()


@router.get("/status", response_model=StatusBanner, tags=["dashboard"])
def status(provider: ProviderDep) -> StatusBanner:
    return provider.get_status()


@router.get("/ticker", response_model=TickerResponse, tags=["dashboard"])
def ticker(provider: ProviderDep) -> TickerResponse:
    return provider.get_ticker()


@router.get("/kpis", response_model=KpiResponse, tags=["dashboard"])
def kpis(provider: ProviderDep) -> KpiResponse:
    return provider.get_kpis()


@router.get("/map/incidents", response_model=MapIncidentsResponse, tags=["map"])
def map_incidents(provider: ProviderDep) -> MapIncidentsResponse:
    return provider.get_map_incidents()


@router.get("/map/routes", response_model=MapRoutesResponse, tags=["map"])
def map_routes(provider: ProviderDep) -> MapRoutesResponse:
    return provider.get_map_routes()


@router.get("/news", response_model=NewsResponse, tags=["news"])
def news(
    provider: ProviderDep,
    category: NewsCategory = Query(default="all"),
    limit: int = Query(default=6, ge=1, le=20),
) -> NewsResponse:
    return provider.get_news(category, limit)


@router.get("/markets/movers", response_model=MoversResponse, tags=["markets"])
def markets_movers(provider: ProviderDep) -> MoversResponse:
    return provider.get_movers()


@router.get("/minerals/exposure", response_model=MineralsExposureResponse, tags=["minerals"])
def minerals_exposure(provider: ProviderDep) -> MineralsExposureResponse:
    return provider.get_minerals_exposure()


@router.get("/sources", response_model=SourcesResponse, tags=["meta"])
def sources(provider: ProviderDep) -> SourcesResponse:
    return provider.get_sources()


@router.get("/timeline", response_model=TimelineResponse, tags=["dashboard"])
def timeline(provider: ProviderDep) -> TimelineResponse:
    return provider.get_timeline()

