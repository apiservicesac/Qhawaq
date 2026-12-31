import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { useSources } from '@/modules/sources'

export function useReadingNote(): string | undefined {
  const { t } = useTranslation('earthquakes')
  const format = useFormat()
  const source = useSources().data?.find(({ name }) => name === 'igp_earthquakes')
  if (!source?.last_success_at) return undefined
  return t('read_at', { agency: source.agency, hour: format.hour(source.last_success_at) })
}
