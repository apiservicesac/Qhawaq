import type { Position } from 'geojson'
import { create } from 'zustand'

interface ZoneStore {
  corners: Position[]
  // Grows each time people start over, so the map forgets the last drawing.
  attempt: number
  draw:    (corners: Position[]) => void
  clear:   () => void
}

export const useZoneStore = create<ZoneStore>()(set => ({
  corners: [],
  attempt: 0,
  draw:    corners => set({ corners }),
  clear:   () => set(state => ({ corners: [], attempt: state.attempt + 1 })),
}))
