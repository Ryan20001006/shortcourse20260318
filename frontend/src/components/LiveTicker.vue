<template>
  <section class="panel-glass overflow-hidden rounded-[24px] px-0 py-3 fade-rise">
    <div v-if="loading" class="flex gap-4 px-4">
      <div v-for="index in 6" :key="index" class="skeleton h-12 w-44 rounded-2xl"></div>
    </div>
    <div v-else-if="items.length" class="overflow-hidden">
      <div class="ticker-track flex gap-3 px-4">
        <TickerItemCard v-for="(item, index) in doubledItems" :key="`${item.symbol}-${item.context}-${index}`" :item="item" />
      </div>
    </div>
    <div v-else class="px-4 text-sm text-slate-400">No live indicator data available.</div>
  </section>
</template>

<script setup lang="ts">
import { computed } from 'vue'

import type { TickerItem } from '@/types/api'
import TickerItemCard from './TickerItemCard.vue'

const props = defineProps<{
  items: TickerItem[]
  loading: boolean
}>()

const doubledItems = computed(() => [...props.items, ...props.items])
</script>
