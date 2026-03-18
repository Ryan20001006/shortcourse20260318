<template>
  <section class="grid gap-4 sm:grid-cols-2">
    <article
      v-for="card in displayedItems"
      :key="card.id"
      class="panel rounded-[24px] p-4 transition-transform duration-300 hover:-translate-y-0.5"
    >
      <template v-if="loading">
        <div class="skeleton h-4 w-24 rounded-full"></div>
        <div class="mt-3 skeleton h-8 w-32 rounded-2xl"></div>
        <div class="mt-3 skeleton h-4 w-full rounded-xl"></div>
        <div class="mt-4 skeleton h-16 w-full rounded-2xl"></div>
      </template>
      <template v-else>
        <div class="flex items-start justify-between gap-3">
          <div>
            <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">{{ card.title }}</p>
            <div class="mt-2 flex items-end gap-3">
              <p class="text-2xl font-semibold text-white">{{ card.value }}</p>
              <span class="text-xs" :class="deltaClass(card.direction)">{{ card.delta }}</span>
            </div>
          </div>
          <span
            v-if="card.degraded"
            class="rounded-full border border-amber-400/25 bg-amber-500/10 px-2.5 py-1 text-[10px] uppercase tracking-[0.24em] text-amber-100"
          >
            Degraded
          </span>
        </div>
        <p class="mt-3 text-sm leading-6 text-slate-400">{{ card.description }}</p>
        <div class="mt-4 flex h-16 items-end gap-1">
          <span
            v-for="(value, index) in scaledSparkline(card.sparkline)"
            :key="`${card.id}-${index}`"
            class="flex-1 rounded-t-full bg-gradient-to-t from-cyan-400/30 to-cyan-200/80"
            :style="{ height: `${value}%` }"
          ></span>
        </div>
      </template>
    </article>
  </section>
</template>

<script setup lang="ts">
import { computed } from 'vue'

import type { KpiCard } from '@/types/api'

const props = defineProps<{
  items: KpiCard[]
  loading: boolean
}>()

const displayedItems = computed(() =>
  props.loading
    ? Array.from({ length: 5 }, (_, index) => ({
        id: `skeleton-${index}`,
        title: '',
        value: '',
        delta: '',
        direction: 'flat' as const,
        description: '',
        sparkline: [],
        source: '',
        degraded: false,
      }))
    : props.items,
)

function deltaClass(direction: KpiCard['direction']) {
  if (direction === 'up') return 'text-rose-200'
  if (direction === 'down') return 'text-emerald-200'
  return 'text-slate-400'
}

function scaledSparkline(values: number[]): number[] {
  const max = Math.max(...values, 1)
  return values.map((value) => Math.max(18, (value / max) * 100))
}
</script>

