import { useTranslation } from 'react-i18next'
import IconTile from '@/components/icon_tile'
import InfoRow from '@/components/info_row'
import { useFormat } from '@/hooks/use_format'
import { today } from '@/lib/days'
import { HAZARD_ICONS, HazardBadge, shortLevel } from '@/modules/hazards'
import { hazardOutlook } from '../lib/hazard_outlook'
import type { PlaceHazard } from '../types/place.types'

export default function HazardRow({ hazard }: { hazard: PlaceHazard }) {
  const { t } = useTranslation(['place', 'hazards'])
  const format = useFormat()
  const { kind, source } = hazard
  const { level, rise } = hazardOutlook(hazard, today())
  const describe = () => {
    if (rise) return t('rises', { level: shortLevel(kind, rise.level), day: format.dayShort(rise.day) })
    if (level === null) return t('no_data_today')
    if (level === 0 && kind === 'weather') return t('no_warning')
    return t('today_from', { agency: source.agency })
  }
  return (
    <InfoRow lead={<IconTile icon={HAZARD_ICONS[kind]} />} title={t(`hazards:names.${kind}`)} detail={describe()}>
      <HazardBadge kind={kind} level={level} />
    </InfoRow>
  )
}
