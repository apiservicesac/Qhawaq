import type { AppModule } from './types'

// Each module after the ones it depends on.
export function moduleOrder(modules: AppModule[]): AppModule[] {
  const byName = new Map(modules.map(module => [module.manifest.name, module]))
  const ordered = new Set<AppModule>()

  function visit(name: string, chain: string[]) {
    if (chain.includes(name)) throw new Error(`Circular dependency: ${[...chain, name].join(' → ')}`)
    const module = byName.get(name)
    if (!module) throw new Error(`Missing module "${name}", required by ${chain.at(-1)}`)
    if (ordered.has(module)) return
    for (const dependency of module.manifest.depends ?? []) visit(dependency, [...chain, name])
    ordered.add(module)
  }

  for (const module of modules) visit(module.manifest.name, [])
  return [...ordered]
}
