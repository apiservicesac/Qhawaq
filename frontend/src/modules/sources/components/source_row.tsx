import { useTranslation } from 'react-i18next'
import { CheckIcon, TriangleAlertIcon } from 'lucide-react'
import Badge from '@/components/badge'
import { Cell, DataRow } from '@/components/data_table'
import IconTile from '@/components/icon_tile'
import { useFormat } from '@/hooks/use_format'
import type { Api } from '@/lib/api.schemas'
import { dayOf } from '@/lib/days'
import i18next, { translateIn } from '@/lib/i18n'
import { SOURCE_ICONS, STATE_TONES, UNKNOWN_SOURCE_ICON } from '../lib/constants'
import { readInterval } from '../lib/interval'

export default function SourceRow({ source }: { source: Api<'SourceResponse'> }) {
  const { t } = useTranslation('sources')
  const format = useFormat()
  const { name, title, agency, state, last_success_at, interval_seconds, url } = source
  const { unit, count } = readInterval(interval_seconds)
  const shownName = i18next.exists(`sources:names.${name}`) ? translateIn('sources')(`names.${name}`) : title
  const shownAgency = i18next.exists(`sources:agencies.${name}`) ? translateIn('sources')(`agencies.${name}`) : agency
  const readAt = last_success_at ? `${format.dayShort(dayOf(last_success_at))}, ${format.hour(last_success_at)}` : t('never')
  return (
    <DataRow>
      <Cell>
        <span className="flex items-center gap-3.5">
          <IconTile icon={SOURCE_ICONS[name] ?? UNKNOWN_SOURCE_ICON} />
          <span className="font-semibold leading-tight">{shownName}</span>
        </span>
      </Cell>
      <Cell>{shownAgency}</Cell>
      <Cell><span className="text-muted-foreground shell:hidden">{t('read_every')}: </span>{t(`every.${unit}`, { count })}</Cell>
      <Cell><span className="text-muted-foreground shell:hidden">{t('last_reading')}: </span>{readAt}</Cell>
      <Cell><Badge tone={STATE_TONES[state]} icon={state === 'current' ? CheckIcon : TriangleAlertIcon}>{t(`states.${state}`)}</Badge></Cell>
      <Cell className="shell:text-right">
        <a href={url} target="_blank" rel="noreferrer" className="whitespace-nowrap font-semibold text-primary hover:underline">{t('see_original')}</a>
      </Cell>
    </DataRow>
  )
}
