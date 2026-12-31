import { useTranslation } from 'react-i18next'
import { useLanguage } from '@/hooks/use_language'

export default function LanguageButton() {
  const { t, i18n } = useTranslation('shell')
  const language = useLanguage()
  return (
    <button type="button" aria-label={t('change_language')} title={t('change_language')}
      onClick={() => void i18n.changeLanguage(language === 'es' ? 'en' : 'es')}
      className="grid size-11.5 place-items-center rounded-md text-ui-small font-semibold uppercase text-primary transition-colors hover:bg-accent">
      {language}
    </button>
  )
}
