import { useTranslation } from 'react-i18next'
import { DownloadIcon } from 'lucide-react'
import Button from '@/components/button'
import { Cell, DataRow } from '@/components/data_table'
import IconTile from '@/components/icon_tile'
import { useDownload } from '../api/use_download'
import { DATASET_ICONS, UNKNOWN_DATASET_ICON } from '../lib/constants'
import { datasetDetail, datasetName } from '../lib/dataset_texts'
import type { Dataset, DownloadRequest } from '../types/downloads.types'

export default function DatasetRow({ dataset, request, isTooLong }: {
  dataset: Dataset; request: Omit<DownloadRequest, 'datasets'>; isTooLong: boolean
}) {
  const { t } = useTranslation('downloads')
  const download = useDownload()
  const name = datasetName(dataset)
  const longest = t('longest', { count: dataset.longest_days })
  return (
    <DataRow>
      <Cell>
        <span className="flex items-center gap-3.5">
          <IconTile icon={DATASET_ICONS[dataset.name] ?? UNKNOWN_DATASET_ICON} />
          <span>
            <span className="block font-semibold leading-tight">{name}</span>
            <span className="block text-ui-meta text-muted-foreground">{datasetDetail(dataset)}</span>
          </span>
        </span>
      </Cell>
      <Cell className="max-shell:hidden">{dataset.source}</Cell>
      <Cell className="max-shell:hidden">{longest}</Cell>
      <Cell className="text-right">
        <Button variant="secondary" size="small" icon={DownloadIcon} loading={download.isPending} disabled={isTooLong}
          title={isTooLong ? t('too_long', { count: dataset.longest_days }) : undefined} aria-label={t('download_dataset', { name })}
          onClick={() => download.mutate({ ...request, datasets: [dataset.name] })} className="max-shell:w-full">
          {t('download')}
        </Button>
        {isTooLong && <span className="mt-1 block text-ui-meta text-muted-foreground shell:hidden">{t('too_long', { count: dataset.longest_days })}</span>}
      </Cell>
    </DataRow>
  )
}
