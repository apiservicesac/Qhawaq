// A path such as /tiles means the same site as the page.
const addressOf = (address: string) => new URL(address, window.location.origin).href.replace(/\/$/, '')

export const env = {
  API_BASE:       addressOf(import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:3100'),
  TILES_BASE:     addressOf(import.meta.env.VITE_TILES_URL ?? 'http://127.0.0.1:3101/tiles'),
  GEOSERVER_BASE: addressOf(import.meta.env.VITE_GEOSERVER_URL ?? 'http://127.0.0.1:3102/geoserver'),
} as const
