import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { useCursorPoint } from '../hooks/use_cursor_point'

export default function CursorPoint() {
  const { t } = useTranslation('map')
  const format = useFormat()
  const point = useCursorPoint()
  if (!point) return null
  const latitude = `${format.number(Math.abs(point.latitude), 3)}° ${point.latitude < 0 ? t('south') : t('north')}`
  const longitude = `${format.number(Math.abs(point.longitude), 3)}° ${point.longitude < 0 ? t('west') : t('east')}`
  return <span>{latitude}, {longitude}</span>
}
