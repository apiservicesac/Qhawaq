import { useTranslation } from 'react-i18next'
import EmptyState from '@/components/empty_state'
import LoadFailed from '@/components/load_failed'
import PanelHeader from '@/components/panel_header'
import SegmentedControl from '@/components/segmented_control'
import TableSkeleton from '@/components/table_skeleton'
import { ActivityIcon } from 'lucide-react'
import { SidePanel, useMapState } from '@/modules/map'
import { useEarthquakes } from '../api/use_earthquakes'
import { useReadingNote } from '../hooks/use_reading_note'
import { PERIODS } from '../lib/constants'
import { useFiltersStore } from '../stores/filters_store'
import EarthquakeRow from './earthquake_row'
import MagnitudeSlider from './magnitude_slider'

export default function EarthquakesPanel() {
  const { t } = useTranslation('earthquakes')
  const { panel, closePanel } = useMapState()
  const { period, setPeriod } = useFiltersStore()
  const { data, error, refetch } = useEarthquakes()
  const note = useReadingNote()
  if (panel !== 'earthquakes') return null
  return (
    <SidePanel label={t('title')}>
      <PanelHeader title={t('title')} description={note} closeLabel={t('close')} onClose={closePanel} />
      <SegmentedControl label={t('period')} value={period} onChange={setPeriod} className="mt-3"
        options={PERIODS.map(value => ({ value, label: t(`periods.${value}`) }))} />
      <MagnitudeSlider />
      {error && <LoadFailed error={error} onRetry={refetch} />}
      {!data && !error && <TableSkeleton rows={6} />}
      {data?.length === 0 && <EmptyState icon={ActivityIcon} title={t('none')} description={t('none_hint')} />}
      {data && data.length > 0 && (
        <>
          <div className="flex items-baseline justify-between gap-2 pb-2">
            <p className="text-ui-lead font-semibold">{t('count', { count: data.length })}</p>
            <p className="text-ui-meta text-muted-foreground">{t('newest_first')}</p>
          </div>
          <ul>{data.map(earthquake => <EarthquakeRow key={earthquake.code} earthquake={earthquake} />)}</ul>
        </>
      )}
    </SidePanel>
  )
}
