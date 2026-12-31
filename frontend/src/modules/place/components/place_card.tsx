import { useTranslation } from 'react-i18next'
import { MapPinIcon } from 'lucide-react'
import EmptyState from '@/components/empty_state'
import LoadFailed from '@/components/load_failed'
import PanelHeader from '@/components/panel_header'
import { statusOf } from '@/lib/api'
import { SidePanel, useMapState } from '@/modules/map'
import { useLookup } from '../api/use_lookup'
import PlaceDetails from './place_details'
import PlaceSkeleton from './place_skeleton'

const NOT_FOUND = 404

export default function PlaceCard() {
  const { t } = useTranslation('place')
  const { point, panel, leavePoint } = useMapState()
  const { data, error, refetch } = useLookup(point)
  if (!point || panel) return null
  const isOutside = error !== null && statusOf(error) === NOT_FOUND
  return (
    <SidePanel label={t('card')}>
      {data && <PlaceDetails lookup={data} onClose={leavePoint} />}
      {!data && <PanelHeader title={t('chosen_point')} closeLabel={t('close_card')} onClose={leavePoint} />}
      {isOutside && <EmptyState icon={MapPinIcon} title={t('outside')} description={t('outside_hint')} />}
      {error && !data && !isOutside && <LoadFailed error={error} onRetry={refetch} className="mt-3" />}
      {!data && !error && <PlaceSkeleton />}
    </SidePanel>
  )
}
