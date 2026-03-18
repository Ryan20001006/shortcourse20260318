<template>
  <section class="panel rounded-[30px] p-5">
    <div class="mb-5 flex flex-col gap-4 lg:flex-row lg:items-end lg:justify-between">
      <div>
        <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Intelligence Feed</p>
        <h3 class="mt-1 text-2xl font-semibold text-white">Breaking news and narrative shifts</h3>
      </div>
      <div class="flex flex-wrap gap-2">
        <button
          v-for="category in categories"
          :key="category"
          type="button"
          class="rounded-full border px-3 py-1.5 text-[11px] uppercase tracking-[0.24em] transition"
          :class="category === selectedCategory ? 'border-cyan-300/40 bg-cyan-400/10 text-cyan-100' : 'border-white/10 bg-white/[0.03] text-slate-400 hover:text-slate-200'"
          @click="emit('change-category', category)"
        >
          {{ category }}
        </button>
      </div>
    </div>

    <div class="space-y-3">
      <template v-if="loading">
        <div v-for="index in 5" :key="index" class="skeleton h-28 rounded-2xl"></div>
      </template>
      <template v-else-if="items.length">
        <article
          v-for="item in items"
          :key="item.id"
          class="rounded-[22px] border border-white/8 bg-gradient-to-r from-white/[0.04] to-transparent p-4 transition-colors duration-300 hover:border-white/16"
        >
          <div class="flex items-start justify-between gap-4">
            <div>
              <div class="mb-2 flex flex-wrap items-center gap-2">
                <span class="rounded-full border border-white/10 bg-white/[0.04] px-2.5 py-1 text-[10px] uppercase tracking-[0.24em] text-slate-400">
                  {{ item.category }}
                </span>
                <span class="text-xs uppercase tracking-[0.2em]" :class="urgencyClass(item.urgency)">
                  {{ item.urgency }} urgency
                </span>
              </div>
              <h4 class="max-w-3xl text-lg font-medium text-white">{{ item.title }}</h4>
              <p class="mt-2 max-w-3xl text-sm leading-6 text-slate-400">{{ item.summary }}</p>
            </div>
            <a
              v-if="item.url"
              :href="item.url"
              target="_blank"
              rel="noreferrer"
              class="hidden rounded-full border border-white/10 px-3 py-1.5 text-[11px] uppercase tracking-[0.22em] text-slate-300 hover:bg-white/[0.05] lg:inline-flex"
            >
              Open
            </a>
          </div>
          <div class="mt-4 flex items-center justify-between gap-4 text-xs text-slate-500">
            <span>{{ item.source }} · {{ item.region }}</span>
            <span>{{ formatTime(item.published_at) }}</span>
          </div>
        </article>
      </template>
      <div v-else class="rounded-2xl border border-white/8 bg-black/20 p-6 text-sm text-slate-400">
        No stories matched the current filter.
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { NewsCategory, NewsItem } from '@/types/api'

defineProps<{
  items: NewsItem[]
  loading: boolean
  selectedCategory: NewsCategory
}>()

const emit = defineEmits<{
  'change-category': [category: NewsCategory]
}>()

const categories: NewsCategory[] = ['all', 'security', 'energy', 'shipping', 'minerals', 'macro']

function urgencyClass(level: NewsItem['urgency']) {
  if (level === 'high') return 'text-rose-200'
  if (level === 'medium') return 'text-amber-100'
  return 'text-slate-500'
}

function formatTime(value: string): string {
  return new Intl.DateTimeFormat('en-GB', {
    dateStyle: 'medium',
    timeStyle: 'short',
    timeZone: 'Europe/London',
  }).format(new Date(value))
}
</script>
