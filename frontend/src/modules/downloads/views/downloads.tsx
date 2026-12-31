import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { DownloadIcon } from 'lucide-react'
import { DataBody, DataHead, DataTable, HeadCell } from '@/components/data_table'
import LoadFailed from '@/components/load_failed'
import Page from '@/components/page'
import TableSkeleton from '@/components/table_skeleton'
import { useQueryParams } from '@/hooks/use_query_params'
import { daysInRange } from '@/lib/date_range'
import { addDays, today } from '@/lib/days'
import { useDatasets } from '../api/use_datasets'
import DatasetRow from '../components/dataset_row'
import DatesFilter from '../components/dates_filter'
import FormatControl from '../components/format_control'
import PlaceFilter from '../components/place_filter'
import type { FileFormat } from '../types/downloads.types'

export default function DownloadsPage() {
  const { t } = useTranslation('downloads')
  const [params, update] = useQueryParams()
  const [range, setRange] = useState(() => ({ start: addDays(today(), -1), end: today() }))
  const [format, setFormat] = useState<FileFormat>('csv')
  const { data, error, refetch } = useDatasets()
  const place = params.get('place')
  return (
    <Page title={t('title')} description={t('description')} icon={DownloadIcon}>
      <section className="rounded-lg border border-border bg-card">
        <div className="flex gap-2.5 px-5 py-4 max-shell:flex-col max-shell:px-4">
          <PlaceFilter code={place} onChange={code => update({ place: code })} />
          <DatesFilter value={range} onChange={setRange} />
          <FormatControl value={format} onChange={setFormat} className="shell:w-90 [&>label]:min-h-9.25" />
        </div>
        {error && <LoadFailed error={error} onRetry={refetch} className="mx-5 mb-5" />}
        {!data && !error && <TableSkeleton rows={7} />}
        {data && (
          <DataTable>
            <DataHead>
              <HeadCell>{t('data')}</HeadCell>
              <HeadCell>{t('source')}</HeadCell>
              <HeadCell>{t('most_per_file')}</HeadCell>
              <HeadCell><span className="sr-only">{t('download')}</span></HeadCell>
            </DataHead>
            <DataBody>
              {data.map(dataset => (
                <DatasetRow key={dataset.name} dataset={dataset} isTooLong={daysInRange(range) > dataset.longest_days}
                  request={{ ...range, format, place: place ?? undefined }} />
              ))}
            </DataBody>
          </DataTable>
        )}
      </section>
    </Page>
  )
}
