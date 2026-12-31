import { useTranslation } from 'react-i18next'
import SegmentedControl from '@/components/segmented_control'
import { useLanguage } from '@/hooks/use_language'
import { useThemeStore } from '@/stores/theme_store'
import { SECTIONS } from '../lib/constants'
import PhoneMenuLink from './phone_menu_link'

export default function PhoneMenu() {
  const { t, i18n } = useTranslation('shell')
  const language = useLanguage()
  const { theme, setTheme } = useThemeStore()
  return (
    <nav aria-label={t('navigation')} className="fixed inset-x-0 bottom-0 top-topbar-phone grid content-start gap-1 overflow-y-auto bg-card p-4">
      {SECTIONS.map(section => <PhoneMenuLink key={section.id} section={section} />)}
      <div className="mt-3 grid gap-3.5 border-t border-rule pt-4">
        <div className="grid gap-1.5">
          <span className="text-ui-small font-medium">{t('language')}</span>
          <SegmentedControl label={t('language')} value={language} onChange={next => void i18n.changeLanguage(next)}
            options={[{ value: 'es', label: 'Español' }, { value: 'en', label: 'English' }]} />
        </div>
        <div className="grid gap-1.5">
          <span className="text-ui-small font-medium">{t('theme')}</span>
          <SegmentedControl label={t('theme')} value={theme} onChange={setTheme}
            options={[{ value: 'light', label: t('light') }, { value: 'dark', label: t('dark') }]} />
        </div>
      </div>
      <p className="pt-5 text-ui-meta text-muted-foreground">{t('emergency')}</p>
    </nav>
  )
}
