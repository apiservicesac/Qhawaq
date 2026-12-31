import { useTranslation } from 'react-i18next'
import Badge from '@/components/badge'
import { fullLevel } from '../lib/level_name'
import { toneOfLevel } from '../lib/level_tone'
import type { HazardKind } from '../types/hazards.types'

export default function HazardBadge({ kind, level }: { kind: HazardKind; level: number | null }) {
  const { t } = useTranslation('hazards')
  if (level === null) return <Badge>{t('no_data')}</Badge>
  if (level === 0) return <Badge>{t(`absent.${kind}`)}</Badge>
  return <Badge tone={toneOfLevel(kind, level)}>{fullLevel(kind, level)}</Badge>
}
