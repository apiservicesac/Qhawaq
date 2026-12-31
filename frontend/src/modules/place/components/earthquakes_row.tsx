import { useTranslation } from 'react-i18next'
import { ActivityIcon } from 'lucide-react'
import IconTile from '@/components/icon_tile'
import InfoRow from '@/components/info_row'
import { useFormat } from '@/hooks/use_format'
import type { Lookup } from '../types/place.types'

export default function EarthquakesRow({ earthquakes }: { earthquakes: Lookup['earthquakes'] }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const { count, within_kilometers: kilometers, strongest } = earthquakes
  const near = t('within', { kilometers })
  const magnitude = strongest?.magnitude
  return (
    <InfoRow lead={<IconTile icon={ActivityIcon} />} title={count === 0 ? t('no_earthquakes') : t('earthquakes', { count })}
      detail={magnitude ? `${near}. ${t('strongest', { magnitude: format.number(magnitude, 1) })}` : near} />
  )
}
