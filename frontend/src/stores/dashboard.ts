import { computed, ref } from 'vue'
import { defineStore } from 'pinia'

import { apiClient } from '@/api/client'
import type {
  DashboardPayload,
  HealthState,
  NewsCategory,
  StatusBanner,
} from '@/types/api'

const REFRESH_INTERVAL_MS = Number(import.meta.env.VITE_REFRESH_INTERVAL_MS ?? 60000)

export const useDashboardStore = defineStore('dashboard', () => {
  const data = ref<DashboardPayload | null>(null)
  const loading = ref(true)
  const refreshing = ref(false)
  const error = ref<string | null>(null)
  const selectedCategory = ref<NewsCategory>('all')
  const lastUpdated = ref<string | null>(null)

  let refreshHandle: number | null = null

  const sourceHealth = computed<HealthState>(() => {
    if (!data.value) return 'ok'
    if (data.value.sources.items.some((item) => item.status === 'degraded')) return 'degraded'
    if (data.value.sources.items.some((item) => item.status === 'down')) return 'down'
    return 'ok'
  })

  const hasDegradedData = computed(() => sourceHealth.value !== 'ok' || Boolean(data.value?.status.degraded))

  async function fetchDashboard(isBackground = false) {
    if (isBackground) {
      refreshing.value = true
    } else {
      loading.value = true
    }
    error.value = null

    try {
      const [status, ticker, kpis, incidents, routes, news, movers, minerals, sources] = await Promise.all([
        apiClient.getStatus(),
        apiClient.getTicker(),
        apiClient.getKpis(),
        apiClient.getIncidents(),
        apiClient.getRoutes(),
        apiClient.getNews(selectedCategory.value, 6),
        apiClient.getMovers(),
        apiClient.getMinerals(),
        apiClient.getSources(),
      ])

      data.value = { status, ticker, kpis, incidents, routes, news, movers, minerals, sources }
      lastUpdated.value = new Date().toISOString()
    } catch (fetchError) {
      error.value = fetchError instanceof Error ? fetchError.message : 'Failed to load dashboard data.'
    } finally {
      loading.value = false
      refreshing.value = false
    }
  }

  async function setCategory(category: NewsCategory) {
    selectedCategory.value = category
    if (data.value) {
      await fetchDashboard(true)
    }
  }

  function startAutoRefresh() {
    stopAutoRefresh()
    refreshHandle = window.setInterval(() => {
      void fetchDashboard(true)
    }, REFRESH_INTERVAL_MS)
  }

  function stopAutoRefresh() {
    if (refreshHandle !== null) {
      window.clearInterval(refreshHandle)
      refreshHandle = null
    }
  }

  const status = computed<StatusBanner | null>(() => data.value?.status ?? null)

  return {
    data,
    loading,
    refreshing,
    error,
    selectedCategory,
    lastUpdated,
    sourceHealth,
    hasDegradedData,
    status,
    fetchDashboard,
    setCategory,
    startAutoRefresh,
    stopAutoRefresh,
  }
})

