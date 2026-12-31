import { componentRegistry } from '../component_registry'

export function Slot({ name }: { name: string }) {
  return componentRegistry.resolve(name).map((entry, index) => <entry.component key={index} />)
}
