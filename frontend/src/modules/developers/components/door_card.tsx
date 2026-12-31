import { useTranslation } from 'react-i18next'
import { CopyIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import IconTile from '@/components/icon_tile'
import { useCopy } from '@/hooks/use_copy'
import type { DOORS } from '../lib/constants'
import { onOneLine } from '../lib/on_one_line'

export default function DoorCard({ door: { id, icon, code } }: { door: typeof DOORS[number] }) {
  const { t } = useTranslation('developers')
  const copy = useCopy()
  return (
    <section className="flex min-w-0 flex-col gap-3.5 rounded-lg border border-border bg-card p-4 shell:p-6">
      <div className="flex items-center gap-3.5">
        <IconTile icon={icon} className="size-11" />
        <h2 className="text-ui-heading">{t(`doors.${id}.title`)}</h2>
        <IconButton icon={CopyIcon} label={t('copy')} onClick={() => copy(onOneLine(code), t('copied'))} className="ml-auto" />
      </div>
      <p className="text-ui-small text-muted-foreground">{t(`doors.${id}.description`)}</p>
      <pre tabIndex={0} className="mt-auto overflow-x-auto rounded-md bg-table-head px-4.5 py-4 font-mono text-ui-meta leading-relaxed">{code}</pre>
    </section>
  )
}
