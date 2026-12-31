import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import Logo from '@/components/logo'
import { SECTIONS } from '../lib/constants'
import LanguageButton from './language_button'
import RailLink from './rail_link'
import ThemeButton from './theme_button'

export default function Rail() {
  const { t } = useTranslation('shell')
  return (
    <nav aria-label={t('navigation')} className="sticky top-0 flex h-dvh flex-col items-center gap-1 border-r border-edge bg-card p-4 max-shell:hidden">
      <Link to="/" aria-label={t('home')} className="mb-4.5">
        <Logo className="size-10" />
      </Link>
      {SECTIONS.map(section => <RailLink key={section.id} section={section} />)}
      <div className="mt-auto grid gap-1 border-t border-rule pt-3.5">
        <LanguageButton />
        <ThemeButton />
      </div>
    </nav>
  )
}
