<template>
  <section class="panel subtle-grid relative overflow-hidden rounded-[28px] p-6 fade-rise">
    <div class="absolute inset-0 bg-[radial-gradient(circle_at_right,_rgba(114,228,209,0.14),_transparent_28%)]"></div>
    <div class="relative flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between">
      <div v-if="loading" class="flex-1 space-y-3">
        <div class="skeleton h-4 w-36 rounded-full"></div>
        <div class="skeleton h-9 w-2/3 rounded-2xl"></div>
        <div class="skeleton h-5 w-5/6 rounded-xl"></div>
      </div>
      <template v-else-if="status">
        <div class="max-w-4xl">
          <div class="mb-3 flex items-center gap-3">
            <span
              class="rounded-full border px-3 py-1 text-[11px] font-medium uppercase tracking-[0.24em]"
              :class="pillClass"
            >
              {{ status.risk_level }} risk
            </span>
            <span v-if="degraded" class="text-xs uppercase tracking-[0.26em] text-amber-200/80">
              degraded source coverage
            </span>
          </div>
          <h2 class="max-w-5xl text-2xl font-semibold leading-tight text-white lg:text-[2rem]">
            {{ status.headline }}
          </h2>
          <p class="mt-3 max-w-4xl text-sm leading-7 text-slate-300 lg:text-[15px]">
            {{ status.summary }}
          </p>
        </div>
        <div class="grid gap-3 lg:min-w-[300px]">
          <div class="rounded-2xl border border-white/10 bg-black/20 px-4 py-3">
            <p class="text-[11px] uppercase tracking-[0.28em] text-slate-400">Confidence</p>
            <p class="mt-1 text-sm text-slate-100">{{ status.confidence }}</p>
          </div>
          <div class="rounded-2xl border border-white/10 bg-black/20 px-4 py-3">
            <p class="text-[11px] uppercase tracking-[0.28em] text-slate-400">Last Updated</p>
            <p class="mt-1 text-sm text-slate-100">{{ formatDate(lastUpdated ?? status.last_updated) }}</p>
          </div>
        </div>
      </template>
      <div v-else class="text-sm text-slate-400">No status data available.</div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed } from 'vue'

import type { StatusBanner as StatusBannerModel } from '@/types/api'

const props = defineProps<{
  status: StatusBannerModel | null
  loading: boolean
  degraded: boolean
  lastUpdated: string | null
}>()

const pillClass = computed(() => {
  const level = props.status?.risk_level
  if (level === 'critical') return 'border-rose-400/40 bg-rose-500/12 text-rose-100'
  if (level === 'high') return 'border-amber-400/40 bg-amber-500/12 text-amber-100'
  if (level === 'elevated') return 'border-blue-400/40 bg-blue-500/12 text-blue-100'
  return 'border-emerald-400/40 bg-emerald-500/12 text-emerald-100'
})

function formatDate(value: string): string {
  return new Intl.DateTimeFormat('en-GB', {
    dateStyle: 'medium',
    timeStyle: 'short',
    timeZone: 'Europe/London',
  }).format(new Date(value))
}
</script>

