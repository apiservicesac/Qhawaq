import { create } from 'zustand'
import { FIRST_FILTERS } from '../lib/constants'
import type { Period } from '../types/earthquakes.types'

interface FiltersStore {
  period:       Period
  magnitude:    number
  chosen:       string | null
  setPeriod:    (period: Period) => void
  setMagnitude: (magnitude: number) => void
  choose:       (code: string | null) => void
}

export const useFiltersStore = create<FiltersStore>()(set => ({
  period:       FIRST_FILTERS.period,
  magnitude:    FIRST_FILTERS.magnitude,
  chosen:       null,
  setPeriod:    period => set({ period }),
  setMagnitude: magnitude => set({ magnitude }),
  choose:       chosen => set({ chosen }),
}))
