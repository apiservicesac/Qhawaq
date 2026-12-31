import { useTranslation } from 'react-i18next'
import { toast } from './use_toast'

export function useCopy() {
  const { t } = useTranslation()
  return (text: string, done: string) => {
    if (!window.isSecureContext) {
      toast(t('copy_refused'), text)
      return
    }
    navigator.clipboard.writeText(text).then(() => toast(done), () => toast(t('copy_refused'), text))
  }
}
