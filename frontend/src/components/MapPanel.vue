<template>
  <section class="panel relative overflow-hidden rounded-[30px] p-4 fade-rise">
    <div class="mb-4 flex items-end justify-between gap-4 px-2">
      <div>
        <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Operational Map</p>
        <h3 class="mt-1 text-2xl font-semibold text-white">Strait of Hormuz and adjacent export corridors</h3>
      </div>
      <div class="hidden gap-2 lg:flex">
        <span class="rounded-full border border-rose-400/20 bg-rose-500/8 px-3 py-1 text-[11px] uppercase tracking-[0.2em] text-rose-100">Incident clusters</span>
        <span class="rounded-full border border-cyan-400/20 bg-cyan-500/8 px-3 py-1 text-[11px] uppercase tracking-[0.2em] text-cyan-100">Route overlays</span>
      </div>
    </div>

    <div v-if="loading" class="skeleton h-[560px] rounded-[26px]"></div>
    <div v-else-if="!routes.length && !incidents.length" class="flex h-[560px] items-center justify-center rounded-[26px] border border-white/10 bg-black/20 text-slate-400">
      No map intelligence is available.
    </div>
    <div v-else class="grid gap-4 xl:grid-cols-[1fr_320px]">
      <div class="relative h-[560px] overflow-hidden rounded-[26px] border border-white/10">
        <div ref="mapElement" class="h-full w-full"></div>
        <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_center,_transparent_45%,_rgba(6,8,12,0.48)_100%)]"></div>
      </div>
      <div class="grid gap-3">
        <div class="rounded-[22px] border border-white/8 bg-black/20 p-4">
          <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Flashpoints</p>
          <div class="mt-3 space-y-3">
            <article v-for="incident in incidents" :key="incident.id" class="rounded-2xl border border-white/8 bg-white/[0.03] p-3">
              <div class="flex items-start justify-between gap-2">
                <div>
                  <p class="text-sm font-medium text-white">{{ incident.title }}</p>
                  <p class="mt-1 text-xs text-slate-500">{{ formatTime(incident.timestamp) }}</p>
                </div>
                <span class="rounded-full px-2.5 py-1 text-[10px] uppercase tracking-[0.2em]" :class="severityClass(incident.severity)">
                  {{ incident.severity }}
                </span>
              </div>
              <p class="mt-2 text-sm leading-6 text-slate-400">{{ incident.description }}</p>
            </article>
          </div>
        </div>
        <div class="rounded-[22px] border border-white/8 bg-black/20 p-4">
          <p class="text-[11px] uppercase tracking-[0.28em] text-slate-500">Route Monitor</p>
          <div class="mt-3 space-y-3">
            <div v-for="route in routes" :key="route.id" class="rounded-2xl border border-white/8 bg-white/[0.03] p-3">
              <div class="flex items-center justify-between gap-2">
                <p class="text-sm font-medium text-white">{{ route.name }}</p>
                <span class="text-xs text-slate-400">{{ route.status }}</span>
              </div>
              <p class="mt-1 text-xs uppercase tracking-[0.2em] text-cyan-100/75">{{ route.volume_label }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import maplibregl, { type Map } from 'maplibre-gl'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'

import type { MapIncident, MapRoute } from '@/types/api'

const props = defineProps<{
  incidents: MapIncident[]
  routes: MapRoute[]
  loading: boolean
}>()

const mapElement = ref<HTMLDivElement | null>(null)
let map: Map | null = null

function buildStyle() {
  return {
    version: 8,
    sources: {
      osm: {
        type: 'raster',
        tiles: ['https://tile.openstreetmap.org/{z}/{x}/{y}.png'],
        tileSize: 256,
        attribution: '&copy; OpenStreetMap contributors',
      },
    },
    layers: [
      {
        id: 'osm',
        type: 'raster',
        source: 'osm',
      },
    ],
  }
}

function ensureMap() {
  if (!mapElement.value || map) return
  map = new maplibregl.Map({
    container: mapElement.value,
    style: buildStyle() as never,
    center: [56.25, 26.2],
    zoom: 5.4,
    pitch: 38,
    bearing: -18,
    attributionControl: false,
  })

  map.on('load', () => {
    updateMapData()
  })
}

function updateMapData() {
  if (!map || !map.isStyleLoaded()) return

  const routeGeoJson = {
    type: 'FeatureCollection',
    features: props.routes.map((route) => ({
      type: 'Feature',
      properties: { id: route.id, risk_level: route.risk_level, name: route.name },
      geometry: {
        type: 'LineString',
        coordinates: route.coordinates,
      },
    })),
  }

  const incidentGeoJson = {
    type: 'FeatureCollection',
    features: props.incidents.map((incident) => ({
      type: 'Feature',
      properties: { id: incident.id, severity: incident.severity, title: incident.title },
      geometry: {
        type: 'Point',
        coordinates: [incident.lon, incident.lat],
      },
    })),
  }

  if (map.getSource('routes')) {
    ;(map.getSource('routes') as maplibregl.GeoJSONSource).setData(routeGeoJson as never)
  } else {
    map.addSource('routes', { type: 'geojson', data: routeGeoJson as never })
    map.addLayer({
      id: 'routes-line',
      type: 'line',
      source: 'routes',
      paint: {
        'line-color': [
          'match',
          ['get', 'risk_level'],
          'high',
          '#ff8a65',
          'elevated',
          '#78b8ff',
          '#72e4d1',
        ],
        'line-width': 4,
        'line-opacity': 0.82,
      },
    })
  }

  if (map.getSource('incidents')) {
    ;(map.getSource('incidents') as maplibregl.GeoJSONSource).setData(incidentGeoJson as never)
  } else {
    map.addSource('incidents', { type: 'geojson', data: incidentGeoJson as never })
    map.addLayer({
      id: 'incident-points',
      type: 'circle',
      source: 'incidents',
      paint: {
        'circle-radius': ['match', ['get', 'severity'], 'high', 9, 'medium', 7, 6],
        'circle-color': ['match', ['get', 'severity'], 'high', '#ff7a90', 'medium', '#ffb066', '#72e4d1'],
        'circle-stroke-width': 1.5,
        'circle-stroke-color': '#ffffff',
        'circle-opacity': 0.88,
      },
    })
  }
}

function formatTime(value: string): string {
  return new Intl.DateTimeFormat('en-GB', {
    dateStyle: 'medium',
    timeStyle: 'short',
    timeZone: 'Europe/London',
  }).format(new Date(value))
}

function severityClass(level: MapIncident['severity']) {
  if (level === 'high') return 'bg-rose-500/14 text-rose-100 border border-rose-400/20'
  if (level === 'medium') return 'bg-amber-500/14 text-amber-100 border border-amber-400/20'
  return 'bg-cyan-500/14 text-cyan-100 border border-cyan-400/20'
}

watch(
  () => [props.incidents, props.routes],
  () => {
    updateMapData()
  },
  { deep: true },
)

onMounted(() => {
  ensureMap()
})

onBeforeUnmount(() => {
  map?.remove()
  map = null
})
</script>
