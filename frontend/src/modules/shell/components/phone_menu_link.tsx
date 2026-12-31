import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/utils'
import { useIsCurrent } from '../hooks/use_is_current'
import type { SECTIONS } from '../lib/constants'

export default function PhoneMenuLink({ section }: { section: typeof SECTIONS[number] }) {
  const { t } = useTranslation('shell')
  const current = useIsCurrent(section.within)
  return (
    <Link to={section.to} aria-current={current ? 'page' : undefined}
      className={cn('flex min-h-13 items-center gap-3.5 rounded-md px-3.5 font-medium',
        current ? 'bg-primary font-semibold text-primary-foreground' : 'text-subtle-foreground hover:bg-accent')}>
      <section.icon className="size-5.5" strokeWidth={1.8} aria-hidden />
      {t(`sections.${section.id}`)}
    </Link>
  )
}
