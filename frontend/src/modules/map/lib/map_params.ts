import { addDays, isDay } from '@/lib/days'
import { DAYS_IN_VIEW } from '@/lib/constants'
import type { BaseLayer, Ground, Limit, MapPoint, Overlay, Panel } from '../types/map.types'
import { BASE_LAYERS, FORECAST_HOURS, GROUNDS, LIMITS, NO_LIMITS, NO_OVERLAYS, OVERLAYS, PANELS, TILTED_VIEW } from './constants'

export interface MapParams {
  layer:    BaseLayer
  overlays: Overlay[]
  start:    string
  day:      string
  hour:     number | null
  point:    MapPoint | null
  panel:    Panel | null
  ground:   Ground
  limits:   Limit[]
  isTilted: boolean
}

function readPoint(params: URLSearchParams): MapPoint | null {
  const [latitude, longitude] = [params.get('latitude'), params.get('longitude')]
  if (!latitude || !longitude) return null
  const point = { latitude: Number(latitude), longitude: Number(longitude) }
  return Math.abs(point.latitude) <= 90 && Math.abs(point.longitude) <= 180 ? point : null
}

function readOverlays(text: string | null): Overlay[] {
  if (text === null) return ['earthquakes']
  return OVERLAYS.map(overlay => overlay.id).filter(id => text.split(',').includes(id))
}

function readLimits(text: string | null): Limit[] {
  return LIMITS.filter(limit => text === null || text.split(',').includes(limit))
}

// The address of the page says everything the map shows, so a link opens the same.
export function readMapParams(params: URLSearchParams, today: string): MapParams {
  const wantedStart = params.get('start')
  const start = isDay(wantedStart) && wantedStart <= addDays(today, DAYS_IN_VIEW - 1) ? wantedStart : today
  const wantedDay = params.get('day')
  const inView = isDay(wantedDay) && wantedDay >= start && wantedDay < addDays(start, DAYS_IN_VIEW)
  const hour = Number(params.get('hour'))
  return {
    layer:    BASE_LAYERS.find(layer => layer === params.get('layer')) ?? 'gully',
    overlays: readOverlays(params.get('overlays')),
    start,
    day:      inView ? wantedDay : start,
    hour:     params.has('hour') && FORECAST_HOURS.includes(hour) ? hour : null,
    point:    readPoint(params),
    panel:    PANELS.find(panel => panel === params.get('panel')) ?? null,
    ground:   GROUNDS.find(ground => ground === params.get('ground')) ?? 'relief',
    limits:   readLimits(params.get('limits')),
    isTilted: params.get('view') === TILTED_VIEW,
  }
}

export function writeOverlays(overlays: Overlay[]): string {
  return overlays.length > 0 ? overlays.join(',') : NO_OVERLAYS
}

export function writeLimits(limits: Limit[]): string | null {
  if (limits.length === LIMITS.length) return null
  return limits.length > 0 ? limits.join(',') : NO_LIMITS
}
