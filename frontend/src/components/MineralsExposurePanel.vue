<template>
  <section class="panel rounded-[30px] p-5">
    <div class="mb-5 flex items-end justify-between gap-4">
      <div>
        <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Critical Minerals</p>
        <h3 class="mt-1 text-2xl font-semibold text-white">Supply-chain exposure monitor</h3>
      </div>
      <p class="text-xs text-slate-500">Logistics and downstream sensitivity</p>
    </div>
    <div class="space-y-3">
      <template v-if="loading">
        <div v-for="index in 3" :key="index" class="skeleton h-36 rounded-2xl"></div>
      </template>
      <template v-else-if="items.length">
        <article v-for="item in items" :key="item.id" class="rounded-[22px] border border-white/8 bg-white/[0.03] p-4">
          <div class="flex items-center justify-between gap-4">
            <div>
              <p class="text-lg font-medium text-white">{{ item.material }}</p>
              <p class="mt-1 text-xs uppercase tracking-[0.22em] text-slate-500">{{ item.source }}</p>
            </div>
            <div class="text-right">
              <p class="text-xs uppercase tracking-[0.22em] text-slate-500">Exposure</p>
              <p class="mt-1 text-2xl font-semibold text-white">{{ item.exposure_score }}</p>
            </div>
          </div>
          <div class="mt-4 h-2 rounded-full bg-white/[0.06]">
            <div class="h-2 rounded-full bg-gradient-to-r from-cyan-300 via-amber-300 to-rose-400" :style="{ width: `${item.exposure_score}%` }"></div>
          </div>
          <div class="mt-4 grid gap-3 text-sm leading-6 text-slate-400">
            <p><span class="text-slate-200">Dependency:</span> {{ item.dependency }}</p>
            <p><span class="text-slate-200">Chokepoint:</span> {{ item.chokepoint }}</p>
            <p><span class="text-slate-200">Watchpoint:</span> {{ item.watchpoint }}</p>
          </div>
        </article>
      </template>
      <div v-else class="rounded-2xl border border-white/8 bg-black/20 p-6 text-sm text-slate-400">
        No mineral exposure data available.
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { MineralExposureItem } from '@/types/api'

defineProps<{
  items: MineralExposureItem[]
  loading: boolean
}>()
</script>

