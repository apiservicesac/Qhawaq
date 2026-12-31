import type { MapPoint } from '@/modules/map'

export function placeAddress(path: '/' | '/place', { latitude, longitude }: MapPoint, extra: Record<string, string> = {}): string {
  const params = new URLSearchParams({ latitude: String(latitude), longitude: String(longitude), ...extra })
  return `${path}?${params}`
}
