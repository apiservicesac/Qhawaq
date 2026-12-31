import type { components } from './api.types'

export type Api<SchemaName extends keyof components['schemas']> = components['schemas'][SchemaName]
