<template>
  <section class="panel rounded-[28px] p-5">
    <div class="mb-4 flex flex-col gap-2 lg:flex-row lg:items-end lg:justify-between">
      <div>
        <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Source Attribution</p>
        <h3 class="mt-1 text-xl font-semibold text-white">Feed status and refresh cadence</h3>
      </div>
      <p class="text-xs text-slate-500">{{ lastUpdated ? `Dashboard refreshed ${formatTime(lastUpdated)}` : 'Awaiting first refresh' }}</p>
    </div>
    <div class="grid gap-3 md:grid-cols-2 xl:grid-cols-4">
      <template v-if="loading">
        <div v-for="index in 4" :key="index" class="skeleton h-28 rounded-2xl"></div>
      </template>
      <template v-else-if="items.length">
        <article v-for="item in items" :key="item.id" class="rounded-[22px] border border-white/8 bg-white/[0.03] p-4">
          <div class="flex items-center justify-between gap-3">
            <p class="text-sm font-medium text-white">{{ item.name }}</p>
            <span class="rounded-full px-2.5 py-1 text-[10px] uppercase tracking-[0.2em]" :class="statusClass(item.status)">
              {{ item.status }}
            </span>
          </div>
          <p class="mt-3 text-sm leading-6 text-slate-400">{{ item.attribution }}</p>
          <p class="mt-3 text-xs text-slate-500">
            Updated {{ formatTime(item.last_updated) }} · Every {{ item.refresh_interval_seconds }}s
          </p>
        </article>
      </template>
      <div v-else class="text-sm text-slate-400">No source labels available.</div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { HealthState, SourceLabel } from '@/types/api'

defineProps<{
  items: SourceLabel[]
  loading: boolean
  lastUpdated: string | null
}>()

function formatTime(value: string): string {
  return new Intl.DateTimeFormat('en-GB', {
    dateStyle: 'medium',
    timeStyle: 'short',
    timeZone: 'Europe/London',
  }).format(new Date(value))
}

function statusClass(status: HealthState) {
  if (status === 'ok') return 'border border-emerald-400/20 bg-emerald-500/10 text-emerald-100'
  if (status === 'degraded') return 'border border-amber-400/20 bg-amber-500/10 text-amber-100'
  return 'border border-rose-400/20 bg-rose-500/10 text-rose-100'
}
</script>
