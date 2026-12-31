import { datasetName, type Dataset } from '@/modules/downloads'

export default function DatasetOption({ dataset, checked, onChange }: { dataset: Dataset; checked: boolean; onChange: (checked: boolean) => void }) {
  return (
    <label className="flex min-h-14 items-center gap-3 border-t border-rule py-1.5 text-ui-small">
      <input type="checkbox" checked={checked} onChange={event => onChange(event.target.checked)} className="size-5 shrink-0 accent-primary" />
      <span>
        <span className="block font-semibold leading-tight">{datasetName(dataset)}</span>
        <span className="block text-ui-meta text-muted-foreground">{dataset.source}</span>
      </span>
    </label>
  )
}
