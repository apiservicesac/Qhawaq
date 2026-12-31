import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { MAGNITUDES } from '../lib/constants'
import { useFiltersStore } from '../stores/filters_store'

export default function MagnitudeSlider() {
  const { t } = useTranslation('earthquakes')
  const format = useFormat()
  const { magnitude, setMagnitude } = useFiltersStore()
  return (
    <label className="block py-3 pt-4 text-ui-small font-medium">
      <span className="flex justify-between">
        <span>{t('least_magnitude')}</span>
        <span className="font-semibold">{format.number(magnitude, 1)}</span>
      </span>
      <input type="range" min={MAGNITUDES.least} max={MAGNITUDES.most} step={MAGNITUDES.step} value={magnitude}
        aria-label={t('least_magnitude')} onChange={event => setMagnitude(Number(event.target.value))} className="mt-1 h-7 w-full accent-primary" />
    </label>
  )
}
