<template>
  <section class="panel rounded-[28px] p-5">
    <div class="mb-4 flex items-end justify-between gap-4">
      <div>
        <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Market Movers</p>
        <h3 class="mt-1 text-xl font-semibold text-white">Cross-asset pressure points</h3>
      </div>
      <p class="text-xs text-slate-500">Latest move clusters</p>
    </div>
    <div class="space-y-3">
      <template v-if="loading">
        <div v-for="index in 4" :key="index" class="skeleton h-24 rounded-2xl"></div>
      </template>
      <template v-else-if="items.length">
        <div class="rounded-2xl border border-white/8 bg-black/20 p-3">
          <MoversMiniChart :items="items" />
        </div>
        <article v-for="item in items" :key="item.id" class="rounded-2xl border border-white/8 bg-white/[0.03] p-4">
          <div class="flex items-start justify-between gap-3">
            <div>
              <p class="text-sm font-medium text-white">{{ item.asset }}</p>
              <p class="mt-1 text-xs uppercase tracking-[0.2em] text-slate-500">{{ item.label }}</p>
            </div>
            <span class="text-sm font-medium" :class="moveClass(item.direction)">{{ item.change }}</span>
          </div>
          <p class="mt-3 text-sm leading-6 text-slate-400">{{ item.rationale }}</p>
        </article>
      </template>
      <div v-else class="text-sm text-slate-400">No market movers available.</div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { MarketMover } from '@/types/api'
import MoversMiniChart from './MoversMiniChart.vue'

defineProps<{
  items: MarketMover[]
  loading: boolean
}>()

function moveClass(direction: MarketMover['direction']) {
  if (direction === 'up') return 'text-rose-200'
  if (direction === 'down') return 'text-emerald-200'
  return 'text-slate-400'
}
</script>
