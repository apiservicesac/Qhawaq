const MAP_SERVERS = ['https://gibs.earthdata.nasa.gov', 'https://tiles.maps.eox.at', 'https://tiles.openfreemap.org']

const isAddress = (address?: string): address is string => /^https?:/.test(address ?? '')

export function siteHeaders(servers: (string | undefined)[]): string {
  const origins = [...new Set([...servers.filter(isAddress).map(server => new URL(server).origin), ...MAP_SERVERS])].join(' ')
  return `/*
  Content-Security-Policy: default-src 'self'; img-src 'self' data: blob: ${origins}; connect-src 'self' ${origins}; style-src 'self' 'unsafe-inline'; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(self)
  Strict-Transport-Security: max-age=31536000; includeSubDomains

/
  Cache-Control: no-store

/index.html
  Cache-Control: no-store

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/fonts/*
  Cache-Control: public, max-age=2592000
`
}
