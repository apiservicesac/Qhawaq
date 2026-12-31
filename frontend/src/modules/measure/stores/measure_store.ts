import type { Position } from 'geojson'
import { create } from 'zustand'
import type { MeasureMode } from '../types/measure.types'

interface MeasureStore {
  mode:     MeasureMode
  points:   Position[]
  finished: boolean
  setMode:  (mode: MeasureMode) => void
  add:      (point: Position) => void
  undo:     () => void
  clear:    () => void
  finish:   () => void
}

export const useMeasureStore = create<MeasureStore>()(set => ({
  mode:     'distance',
  points:   [],
  finished: false,
  setMode:  mode => set({ mode }),
  add:      point => set(state => state.finished ? state : { points: [...state.points, point] }),
  undo:     () => set(state => ({ points: state.points.slice(0, -1), finished: false })),
  clear:    () => set({ points: [], finished: false }),
  finish:   () => set({ finished: true }),
}))
