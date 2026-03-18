<template>
  <article class="min-w-[220px] rounded-2xl border border-white/8 bg-white/[0.03] px-4 py-3">
    <div class="flex items-center justify-between gap-4">
      <div>
        <p class="text-[11px] uppercase tracking-[0.24em] text-slate-500">{{ item.symbol }}</p>
        <p class="mt-1 text-sm font-medium text-slate-100">{{ item.label }}</p>
      </div>
      <div class="text-right">
        <p class="text-base font-semibold text-white">{{ item.value }}</p>
        <p class="text-xs" :class="changeClass">{{ item.change }}</p>
      </div>
    </div>
    <p class="mt-2 text-xs text-slate-400">{{ item.context }}</p>
  </article>
</template>

<script setup lang="ts">
import { computed } from 'vue'

import type { TickerItem } from '@/types/api'

const props = defineProps<{
  item: TickerItem
}>()

const changeClass = computed(() => {
  if (props.item.direction === 'up') return 'text-rose-200'
  if (props.item.direction === 'down') return 'text-emerald-200'
  return 'text-slate-400'
})
</script>

