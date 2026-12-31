import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { DownloadIcon, Trash2Icon } from 'lucide-react'
import Button from '@/components/button'
import DateRangeFields from '@/components/date_range_fields'
import LoadFailed from '@/components/load_failed'
import PanelHeader from '@/components/panel_header'
import { addDays, today } from '@/lib/days'
import { FormatControl, useDatasets, useDownload, type FileFormat } from '@/modules/downloads'
import { SidePanel, useMapState } from '@/modules/map'
import { FIRST_DATASETS } from '../lib/constants'
import { polygonText } from '../lib/polygon_text'
import { useZoneStore } from '../stores/zone_store'
import DatasetOption from './dataset_option'

export default function ZonePanel() {
  const { t } = useTranslation('zone')
  const { panel, closePanel } = useMapState()
  const { corners, clear } = useZoneStore()
  const { data: datasets = [], error, refetch } = useDatasets()
  const [chosen, setChosen] = useState<string[]>(FIRST_DATASETS)
  const [range, setRange] = useState(() => ({ start: addDays(today(), -1), end: today() }))
  const [format, setFormat] = useState<FileFormat>('geojson')
  const download = useDownload()
  if (panel !== 'zone') return null
  const isDrawn = corners.length > 0
  const choose = (name: string, checked: boolean) => setChosen(checked ? [...chosen, name] : chosen.filter(other => other !== name))
  return (
    <SidePanel label={t('title')}>
      <PanelHeader title={isDrawn ? t('title') : t('draw')} description={isDrawn ? t('corners', { count: corners.length }) : t('how_to_draw')}
        closeLabel={isDrawn ? t('remove') : t('close')} closeIcon={isDrawn ? Trash2Icon : undefined} onClose={isDrawn ? clear : closePanel} />
      {error && <LoadFailed error={error} onRetry={refetch} className="mt-3" />}
      <div className="mt-3">
        {datasets.map(dataset => (
          <DatasetOption key={dataset.name} dataset={dataset} checked={chosen.includes(dataset.name)} onChange={checked => choose(dataset.name, checked)} />
        ))}
      </div>
      <div className="mb-4 grid gap-4 border-t border-rule pt-3.5">
        <DateRangeFields value={range} onChange={setRange} />
        <FormatControl value={format} onChange={setFormat} />
        <p className="text-ui-meta text-muted-foreground">{t('each_file')}</p>
      </div>
      <Button icon={DownloadIcon} disabled={!isDrawn || chosen.length === 0} loading={download.isPending} className="mt-auto min-h-13"
        onClick={() => download.mutate({ ...range, format, datasets: chosen, polygon: polygonText(corners) })}>
        {isDrawn ? t('download', { count: chosen.length }) : t('draw_first')}
      </Button>
    </SidePanel>
  )
}
