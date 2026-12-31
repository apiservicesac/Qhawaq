import type * as React from 'react'
import type { ComponentRegistry } from './component_registry'

export interface RouteDefinition {
  path: string
  page: () => Promise<{ default: React.ComponentType }>
}

export interface ModuleManifest {
  name:     string
  depends?: string[]
  routes?:  RouteDefinition[]
}

export interface SlotEntry {
  slot:      string
  component: React.ComponentType
  priority:  number
}

export interface Registry {
  components: ComponentRegistry
}

export interface AppModule {
  manifest: ModuleManifest
  setup?:   (registry: Registry) => void
}
