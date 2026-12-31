import { useTranslation } from 'react-i18next'
import { DatabaseIcon } from 'lucide-react'
import { DataBody, DataHead, DataTable, HeadCell } from '@/components/data_table'
import LoadFailed from '@/components/load_failed'
import Page from '@/components/page'
import TableSkeleton from '@/components/table_skeleton'
import { useSources } from '../api/use_sources'
import SourceRow from '../components/source_row'

export default function SourcesPage() {
  const { t } = useTranslation('sources')
  const { data, error, refetch } = useSources()
  return (
    <Page title={t('title')} description={t('description')} icon={DatabaseIcon}>
      <section className="overflow-hidden rounded-lg border border-border bg-card">
        {error && !data && <LoadFailed error={error} onRetry={refetch} className="m-5" />}
        {!data && !error && <TableSkeleton rows={10} />}
        {data && (
          <DataTable>
            <DataHead>
              <HeadCell>{t('data')}</HeadCell>
              <HeadCell>{t('agency')}</HeadCell>
              <HeadCell>{t('read_every')}</HeadCell>
              <HeadCell>{t('last_reading')}</HeadCell>
              <HeadCell>{t('state')}</HeadCell>
              <HeadCell><span className="sr-only">{t('see_original')}</span></HeadCell>
            </DataHead>
            <DataBody>{data.map(source => <SourceRow key={source.name} source={source} />)}</DataBody>
          </DataTable>
        )}
      </section>
    </Page>
  )
}
