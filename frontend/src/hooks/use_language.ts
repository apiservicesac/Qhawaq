import { useTranslation } from 'react-i18next'
import { DEFAULT_LANGUAGE, LANGUAGES } from '@/lib/constants'

export function useLanguage() {
  const { i18n } = useTranslation()
  return LANGUAGES.find(language => language === i18n.language) ?? DEFAULT_LANGUAGE
}
