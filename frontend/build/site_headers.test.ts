import { expect, test } from 'vitest'
import { siteHeaders } from './site_headers.ts'

test('allows each server once, without its path', () => {
  const headers = siteHeaders(['https://api.example.org', 'https://api.example.org/tiles'])
  expect(headers).toContain("connect-src 'self' https://api.example.org https://gibs.earthdata.nasa.gov https://tiles.maps.eox.at https://tiles.openfreemap.org;")
})

test('needs no server when the API is in the same site', () => {
  expect(siteHeaders(['/', undefined])).toContain("connect-src 'self' https://gibs.earthdata.nasa.gov https://tiles.maps.eox.at https://tiles.openfreemap.org;")
})
