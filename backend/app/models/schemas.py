from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


RiskLevel = Literal["low", "guarded", "elevated", "high", "critical"]
Direction = Literal["up", "down", "flat"]
HealthState = Literal["ok", "degraded", "down"]
NewsCategory = Literal["all", "security", "energy", "shipping", "minerals", "macro"]
ImpactLevel = Literal["low", "medium", "high"]


class SourceLabel(BaseModel):
    id: str
    name: str
    category: str
    attribution: str
    status: HealthState
    last_updated: datetime
    refresh_interval_seconds: int


class HealthResponse(BaseModel):
    status: HealthState
    environment: str
    provider: str
    server_time: datetime


class StatusBanner(BaseModel):
    risk_level: RiskLevel
    headline: str
    summary: str
    confidence: str
    last_updated: datetime
    degraded: bool = False
    sources: list[str]


class TickerItem(BaseModel):
    symbol: str
    label: str
    value: str
    change: str
    direction: Direction
    context: str
    source: str


class TickerResponse(BaseModel):
    items: list[TickerItem]
    last_updated: datetime


class KpiCard(BaseModel):
    id: str
    title: str
    value: str
    delta: str
    direction: Direction
    description: str
    sparkline: list[float]
    source: str
    degraded: bool = False


class KpiResponse(BaseModel):
    items: list[KpiCard]
    last_updated: datetime


class MapIncident(BaseModel):
    id: str
    title: str
    category: str
    severity: ImpactLevel
    lat: float
    lon: float
    timestamp: datetime
    description: str
    source: str


class MapRoute(BaseModel):
    id: str
    name: str
    status: str
    risk_level: RiskLevel
    volume_label: str
    coordinates: list[list[float]] = Field(description="[lon, lat] pairs")
    source: str


class MapIncidentsResponse(BaseModel):
    items: list[MapIncident]
    last_updated: datetime


class MapRoutesResponse(BaseModel):
    items: list[MapRoute]
    last_updated: datetime


class NewsItem(BaseModel):
    id: str
    title: str
    summary: str
    category: NewsCategory
    published_at: datetime
    source: str
    region: str
    urgency: ImpactLevel
    url: HttpUrl | None = None


class NewsResponse(BaseModel):
    items: list[NewsItem]
    category: NewsCategory = "all"
    last_updated: datetime


class MarketMover(BaseModel):
    id: str
    asset: str
    label: str
    change: str
    direction: Direction
    rationale: str
    source: str


class MoversResponse(BaseModel):
    items: list[MarketMover]
    last_updated: datetime


class MineralExposureItem(BaseModel):
    id: str
    material: str
    exposure_score: int = Field(ge=0, le=100)
    dependency: str
    chokepoint: str
    watchpoint: str
    source: str


class MineralsExposureResponse(BaseModel):
    items: list[MineralExposureItem]
    last_updated: datetime


class TimelineEvent(BaseModel):
    id: str
    timestamp: datetime
    title: str
    detail: str
    category: NewsCategory


class TimelineResponse(BaseModel):
    items: list[TimelineEvent]
    last_updated: datetime


class SourcesResponse(BaseModel):
    items: list[SourceLabel]
    last_updated: datetime

