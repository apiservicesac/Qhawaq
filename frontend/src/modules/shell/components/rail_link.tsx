import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/utils'
import { useIsCurrent } from '../hooks/use_is_current'
import type { SECTIONS } from '../lib/constants'

export default function RailLink({ section }: { section: typeof SECTIONS[number] }) {
  const { t } = useTranslation('shell')
  const current = useIsCurrent(section.within)
  const label = t(`sections.${section.id}`)
  return (
    <Link to={section.to} aria-label={label} title={label} aria-current={current ? 'page' : undefined}
      className={cn('grid size-11.5 place-items-center rounded-md transition-colors',
        current ? 'bg-primary text-primary-foreground' : 'text-primary hover:bg-accent')}>
      <section.icon className="size-5.5" strokeWidth={1.8} aria-hidden />
    </Link>
  )
}
