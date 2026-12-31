import { useTranslation } from 'react-i18next'
import { ClockIcon, DownloadIcon, LinkIcon } from 'lucide-react'
import Button from '@/components/button'
import ButtonLink from '@/components/button_link'
import { useCopy } from '@/hooks/use_copy'
import { namedPlaces } from '../lib/named_places'
import { placeAddress } from '../lib/place_address'
import type { Lookup } from '../types/place.types'

export default function PlaceActions({ lookup }: { lookup: Lookup }) {
  const { t } = useTranslation('place')
  const copy = useCopy()
  const { district } = namedPlaces(lookup.places)
  return (
    <div className="sticky -bottom-4 -mb-4 mt-auto grid grid-cols-[1fr_auto_auto] gap-2.5 bg-card pb-4 pt-2">
      <ButtonLink icon={ClockIcon} to={placeAddress('/place', lookup)}>{t('see_history')}</ButtonLink>
      <ButtonLink variant="secondary" size="square" icon={DownloadIcon} aria-label={t('download')} title={t('download')}
        to={district ? `/downloads?place=${district.code}` : '/downloads'} />
      <Button variant="secondary" size="square" icon={LinkIcon} aria-label={t('copy_link')} title={t('copy_link')}
        onClick={() => copy(window.location.href, t('link_copied'))} />
    </div>
  )
}
