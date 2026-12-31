import { useTranslation } from 'react-i18next'
import PanelHeader from '@/components/panel_header'
import { useFormat } from '@/hooks/use_format'
import { HAZARD_LAYERS } from '@/modules/map'
import { namedPlaces } from '../lib/named_places'
import type { Lookup } from '../types/place.types'
import CurrentWeather from './current_weather'
import EarthquakesRow from './earthquakes_row'
import HazardRow from './hazard_row'
import LateSourceNotice from './late_source_notice'
import NextDays from './next_days'
import PlaceActions from './place_actions'

export default function PlaceDetails({ lookup, onClose }: { lookup: Lookup; onClose: () => void }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const { department, province, district } = namedPlaces(lookup.places)
  const hazards = HAZARD_LAYERS.flatMap(kind => lookup.hazards.filter(hazard => hazard.kind === kind))
  const where = t('where', { province: province?.name, department: department?.name })
  return (
    <>
      <PanelHeader title={district?.name ?? t('chosen_point')} closeLabel={t('close_card')} onClose={onClose}
        description={`${where}. ${t('altitude', { meters: format.number(lookup.altitude_meters) })}`} />
      {lookup.forecast && <CurrentWeather step={lookup.forecast.steps[0]} />}
      <LateSourceNotice hazards={hazards} />
      {hazards.map(hazard => <HazardRow key={hazard.kind} hazard={hazard} />)}
      <EarthquakesRow earthquakes={lookup.earthquakes} />
      {lookup.forecast && <NextDays steps={lookup.forecast.steps} />}
      <PlaceActions lookup={lookup} />
    </>
  )
}
