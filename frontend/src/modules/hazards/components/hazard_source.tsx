import { useSelectedKind } from '../hooks/use_selected_kind'

export default function HazardSource() {
  return useSelectedKind() ? <span>SENAMHI</span> : null
}
