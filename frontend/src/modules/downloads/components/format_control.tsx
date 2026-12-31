import { useTranslation } from 'react-i18next'
import SegmentedControl from '@/components/segmented_control'
import { FORMATS } from '../lib/constants'
import type { FileFormat } from '../types/downloads.types'

export default function FormatControl({ value, onChange, className }: {
  value: FileFormat; onChange: (format: FileFormat) => void; className?: string
}) {
  const { t } = useTranslation('downloads')
  return <SegmentedControl label={t('format')} value={value} options={FORMATS} onChange={onChange} className={className} />
}
