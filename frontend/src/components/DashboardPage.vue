<template>
  <div class="min-h-screen px-6 py-6 lg:px-8">
    <div class="mx-auto flex max-w-[1680px] flex-col gap-5">
      <header class="fade-rise">
        <div class="flex items-end justify-between gap-6">
          <div>
            <p class="mb-2 text-[11px] uppercase tracking-[0.34em] text-cyan-200/70">StraitWatch Intelligence Console</p>
            <h1 class="text-4xl font-semibold tracking-tight text-white lg:text-5xl">Maritime risk, energy stress, and supply-chain exposure in one view.</h1>
          </div>
          <div class="hidden rounded-3xl border border-white/10 bg-white/4 px-4 py-3 text-right lg:block">
            <p class="text-[11px] uppercase tracking-[0.28em] text-slate-400">Refresh</p>
            <p class="mt-1 text-sm text-slate-200">
              {{ store.refreshing ? 'Syncing live feeds...' : relativeTime(store.lastUpdated) }}
            </p>
          </div>
        </div>
      </header>

      <StatusBanner
        :status="store.status"
        :loading="store.loading"
        :degraded="store.hasDegradedData"
        :last-updated="store.lastUpdated"
      />

      <LiveTicker :items="store.data?.ticker.items ?? []" :loading="store.loading" />

      <section class="grid gap-5 xl:grid-cols-[1.7fr_1fr]">
        <MapPanel
          :incidents="store.data?.incidents.items ?? []"
          :routes="store.data?.routes.items ?? []"
          :loading="store.loading"
        />
        <aside class="grid gap-5">
          <KpiGrid :items="store.data?.kpis.items ?? []" :loading="store.loading" />
          <MarketMoversPanel :items="store.data?.movers.items ?? []" :loading="store.loading" />
        </aside>
      </section>

      <section class="grid gap-5 xl:grid-cols-[1.2fr_0.8fr]">
        <NewsPanel
          :items="store.data?.news.items ?? []"
          :loading="store.loading"
          :selected-category="store.selectedCategory"
          @change-category="store.setCategory"
        />
        <MineralsExposurePanel :items="store.data?.minerals.items ?? []" :loading="store.loading" />
      </section>

      <footer class="grid gap-5 lg:grid-cols-[1fr_auto]">
        <SourcesFooter
          :items="store.data?.sources.items ?? []"
          :loading="store.loading"
          :last-updated="store.lastUpdated"
        />
        <div
          v-if="store.error"
          class="panel rounded-3xl border border-rose-400/30 px-5 py-4 text-sm text-rose-100"
        >
          <div class="mb-1 text-[11px] uppercase tracking-[0.28em] text-rose-200/70">Data State</div>
          {{ store.error }}
        </div>
      </footer>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onBeforeUnmount, onMounted } from 'vue'

import KpiGrid from '@/components/KpiGrid.vue'
import LiveTicker from '@/components/LiveTicker.vue'
import MapPanel from '@/components/MapPanel.vue'
import MarketMoversPanel from '@/components/MarketMoversPanel.vue'
import MineralsExposurePanel from '@/components/MineralsExposurePanel.vue'
import NewsPanel from '@/components/NewsPanel.vue'
import SourcesFooter from '@/components/SourcesFooter.vue'
import StatusBanner from '@/components/StatusBanner.vue'
import { useDashboardStore } from '@/stores/dashboard'

const store = useDashboardStore()

function relativeTime(value: string | null): string {
  if (!value) return 'Waiting for first sync'
  const diffMs = Date.now() - new Date(value).getTime()
  const minutes = Math.max(0, Math.round(diffMs / 60000))
  if (minutes < 1) return 'Updated just now'
  if (minutes === 1) return 'Updated 1 minute ago'
  return `Updated ${minutes} minutes ago`
}

onMounted(() => {
  void store.fetchDashboard()
  store.startAutoRefresh()
})

onBeforeUnmount(() => {
  store.stopAutoRefresh()
})
</script>

