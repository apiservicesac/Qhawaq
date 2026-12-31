import { readFileSync } from 'node:fs'
import { test as base, type Route } from '@playwright/test'

const RECORDED_AT = new Date('2026-12-30T19:30:00-05:00')

// A tile of altitudes where everything is at sea level.
const SEA_LEVEL = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNoYGAAAAGEAIH5/mWIAAAAAElFTkSuQmCC', 'base64')

const answer = (name: string) => readFileSync(new URL(`./answers/${name}.json`, import.meta.url), 'utf8')

function answerName({ pathname, searchParams }: URL): string {
  const path = pathname.replace('/v1/', '')
  if (path === 'places') return { department: 'departments', province: 'provinces' }[searchParams.get('level') ?? ''] ?? 'piura'
  if (path.startsWith('places/')) return 'one_place'
  if (path.startsWith('forecast/')) return path.replace('/', '_')
  if (path.endsWith('/week')) return 'week'
  if (path.startsWith('days/')) return 'day'
  return { 'place/timeline': 'timeline', 'natural-events': 'natural_events' }[path] ?? path
}

async function answerApi(route: Route) {
  const address = new URL(route.request().url())
  if (address.pathname.startsWith('/v1/downloads/')) {
    await route.fulfill({ body: 'code,magnitude\n', contentType: 'text/csv' })
    return
  }
  await route.fulfill({ body: answer(answerName(address)), contentType: 'application/json' })
}

// The answers of a real evening, so the tests need no server and always see the same day.
export const test = base.extend({
  page: async ({ page }, provide) => {
    await page.clock.setFixedTime(RECORDED_AT)
    await page.route('**/v1/**', answerApi)
    await page.route('**/tiles/**', route => route.fulfill({ status: 204, body: '' }))
    await page.route('**/tiles/relief/*/*/*', route => route.fulfill({ body: SEA_LEVEL, contentType: 'image/png' }))
    for (const server of ['gibs.earthdata.nasa.gov', 'tiles.maps.eox.at', 'tiles.openfreemap.org']) {
      await page.route(`https://${server}/**`, route => route.fulfill({ status: 204, body: '' }))
    }
    await provide(page)
  },
})

export { expect } from '@playwright/test'
