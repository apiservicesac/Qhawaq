import { useMutation } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { toastFailure } from '@/hooks/use_toast'
import { api } from '@/lib/api'
import { saveFile } from '@/lib/files'
import { FILE_ENDINGS } from '../lib/constants'
import type { DownloadRequest } from '../types/downloads.types'

// One file for each dataset, one after another so the API is not asked for all at once.
export function useDownload() {
  const { t } = useTranslation('downloads')
  return useMutation({
    mutationFn: async ({ datasets, ...request }: DownloadRequest) => {
      const { format, start, end, place, polygon } = request
      const searchParams = { format, start, end, ...(place && { place }), ...(polygon && { polygon }) }
      for (const dataset of datasets) {
        const content = await api.get(`downloads/${dataset}`, { searchParams, timeout: false }).blob()
        saveFile(content, `qhawaq_${dataset}_${start}_${end}.${FILE_ENDINGS[format]}`)
      }
    },
    onError: error => toastFailure(t('failed'), error),
  })
}
