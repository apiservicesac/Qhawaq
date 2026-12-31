import type { Api } from '@/lib/api.schemas'
import type { PERIODS } from '../lib/constants'

export type Earthquake = Api<'EarthquakeResponse'>
export type Period = typeof PERIODS[number]
