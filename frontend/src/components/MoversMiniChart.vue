<template>
  <div ref="chartElement" class="h-44 w-full"></div>
</template>

<script setup lang="ts">
import * as echarts from 'echarts'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'

import type { MarketMover } from '@/types/api'

const props = defineProps<{
  items: MarketMover[]
}>()

const chartElement = ref<HTMLDivElement | null>(null)
let chart: echarts.ECharts | null = null

function numericChange(change: string): number {
  return Number.parseFloat(change.replace('%', ''))
}

function renderChart() {
  if (!chartElement.value) return
  if (!chart) {
    chart = echarts.init(chartElement.value, undefined, { renderer: 'svg' })
  }

  chart.setOption({
    animationDuration: 650,
    animationEasing: 'cubicOut',
    grid: { left: 8, right: 8, top: 8, bottom: 8, containLabel: true },
    xAxis: {
      type: 'value',
      axisLabel: { color: '#72809a' },
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } },
    },
    yAxis: {
      type: 'category',
      inverse: true,
      axisTick: { show: false },
      axisLine: { show: false },
      axisLabel: { color: '#d9e1f2', fontSize: 11 },
      data: props.items.map((item) => item.asset),
    },
    series: [
      {
        type: 'bar',
        data: props.items.map((item) => ({
          value: numericChange(item.change),
          itemStyle: {
            color: item.direction === 'down' ? '#6ee7b7' : '#ff8ca1',
            borderRadius: [0, 8, 8, 0],
          },
        })),
        label: {
          show: true,
          position: 'right',
          color: '#eef3ff',
          formatter: ({ value }: { value: number }) => `${value > 0 ? '+' : ''}${value}%`,
        },
      },
    ],
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      backgroundColor: 'rgba(10,14,22,0.94)',
      borderColor: 'rgba(255,255,255,0.1)',
      textStyle: { color: '#eef3ff' },
    },
  })
}

watch(
  () => props.items,
  () => {
    renderChart()
  },
  { deep: true },
)

onMounted(() => {
  renderChart()
  window.addEventListener('resize', renderChart)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', renderChart)
  chart?.dispose()
  chart = null
})
</script>
