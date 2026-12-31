import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { dayOf } from '@/lib/days'
import { MapPopup } from '@/modules/map'
import type { Earthquake } from '../types/earthquakes.types'

export default function EarthquakePopup({ earthquake, onClose }: { earthquake: Earthquake; onClose: () => void }) {
  const { t } = useTranslation('earthquakes')
  const format = useFormat()
  const { magnitude, reference, occurred_at, depth_kilometers, intensity, agency } = earthquake
  return (
    <MapPopup point={earthquake} onClose={onClose}
      title={magnitude === null ? t('no_magnitude') : t('magnitude', { magnitude: format.number(magnitude, 1) })}>
      <p>{reference}</p>
      <p>{t('moment', { day: format.dayWithYear(dayOf(occurred_at)), hour: format.hour(occurred_at) })}</p>
      {depth_kilometers !== null && <p>{t('depth', { kilometers: format.number(depth_kilometers) })}</p>}
      {intensity && <p>{t('intensity', { intensity })}</p>}
      <p>{agency}</p>
    </MapPopup>
  )
}
