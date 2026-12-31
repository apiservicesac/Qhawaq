import type { SlotEntry } from './types'

export interface ComponentRegistry {
  add:     (entry: SlotEntry) => void
  resolve: (slot: string) => SlotEntry[]
}

export function createComponentRegistry(): ComponentRegistry {
  const entries: SlotEntry[] = []
  return {
    add: entry => { entries.push(entry) },
    resolve: slot => entries
      .filter(entry => entry.slot === slot)
      .sort((first, second) => second.priority - first.priority),
  }
}

export const componentRegistry = createComponentRegistry()
