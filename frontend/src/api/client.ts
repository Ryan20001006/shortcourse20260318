import type {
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
} from '@/types/api'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'

async function fetchJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`)
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`)
  }
  return (await response.json()) as T
}

export const apiClient = {
  getStatus: () => fetchJson<StatusBanner>('/api/status'),
  getTicker: () => fetchJson<TickerResponse>('/api/ticker'),
  getKpis: () => fetchJson<KpiResponse>('/api/kpis'),
  getIncidents: () => fetchJson<MapIncidentsResponse>('/api/map/incidents'),
  getRoutes: () => fetchJson<MapRoutesResponse>('/api/map/routes'),
  getNews: (category: NewsCategory, limit = 6) =>
    fetchJson<NewsResponse>(`/api/news?category=${encodeURIComponent(category)}&limit=${limit}`),
  getMovers: () => fetchJson<MoversResponse>('/api/markets/movers'),
  getMinerals: () => fetchJson<MineralsExposureResponse>('/api/minerals/exposure'),
  getSources: () => fetchJson<SourcesResponse>('/api/sources'),
}

