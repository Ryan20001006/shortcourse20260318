export type RiskLevel = 'low' | 'guarded' | 'elevated' | 'high' | 'critical'
export type Direction = 'up' | 'down' | 'flat'
export type HealthState = 'ok' | 'degraded' | 'down'
export type NewsCategory = 'all' | 'security' | 'energy' | 'shipping' | 'minerals' | 'macro'
export type ImpactLevel = 'low' | 'medium' | 'high'

export interface SourceLabel {
  id: string
  name: string
  category: string
  attribution: string
  status: HealthState
  last_updated: string
  refresh_interval_seconds: number
}

export interface HealthResponse {
  status: HealthState
  environment: string
  provider: string
  server_time: string
}

export interface StatusBanner {
  risk_level: RiskLevel
  headline: string
  summary: string
  confidence: string
  last_updated: string
  degraded: boolean
  sources: string[]
}

export interface TickerItem {
  symbol: string
  label: string
  value: string
  change: string
  direction: Direction
  context: string
  source: string
}

export interface TickerResponse {
  items: TickerItem[]
  last_updated: string
}

export interface KpiCard {
  id: string
  title: string
  value: string
  delta: string
  direction: Direction
  description: string
  sparkline: number[]
  source: string
  degraded: boolean
}

export interface KpiResponse {
  items: KpiCard[]
  last_updated: string
}

export interface MapIncident {
  id: string
  title: string
  category: string
  severity: ImpactLevel
  lat: number
  lon: number
  timestamp: string
  description: string
  source: string
}

export interface MapRoute {
  id: string
  name: string
  status: string
  risk_level: RiskLevel
  volume_label: string
  coordinates: [number, number][]
  source: string
}

export interface MapIncidentsResponse {
  items: MapIncident[]
  last_updated: string
}

export interface MapRoutesResponse {
  items: MapRoute[]
  last_updated: string
}

export interface NewsItem {
  id: string
  title: string
  summary: string
  category: NewsCategory
  published_at: string
  source: string
  region: string
  urgency: ImpactLevel
  url?: string | null
}

export interface NewsResponse {
  items: NewsItem[]
  category: NewsCategory
  last_updated: string
}

export interface MarketMover {
  id: string
  asset: string
  label: string
  change: string
  direction: Direction
  rationale: string
  source: string
}

export interface MoversResponse {
  items: MarketMover[]
  last_updated: string
}

export interface MineralExposureItem {
  id: string
  material: string
  exposure_score: number
  dependency: string
  chokepoint: string
  watchpoint: string
  source: string
}

export interface MineralsExposureResponse {
  items: MineralExposureItem[]
  last_updated: string
}

export interface TimelineEvent {
  id: string
  timestamp: string
  title: string
  detail: string
  category: NewsCategory
}

export interface TimelineResponse {
  items: TimelineEvent[]
  last_updated: string
}

export interface SourcesResponse {
  items: SourceLabel[]
  last_updated: string
}

export interface DashboardPayload {
  status: StatusBanner
  ticker: TickerResponse
  kpis: KpiResponse
  incidents: MapIncidentsResponse
  routes: MapRoutesResponse
  news: NewsResponse
  movers: MoversResponse
  minerals: MineralsExposureResponse
  sources: SourcesResponse
}

