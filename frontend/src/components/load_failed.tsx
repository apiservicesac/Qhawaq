import { useTranslation } from 'react-i18next'
import { apiMessage } from '@/lib/api'
import Button from './button'
import Callout from './callout'

export default function LoadFailed({ error, onRetry, className }: { error: Error; onRetry: () => unknown; className?: string }) {
  const { t } = useTranslation()
  return (
    <Callout title={t('load_failed')} className={className}>
      <p>{apiMessage(error, t('network_error'))}</p>
      <Button variant="secondary" size="small" className="mt-2.5" onClick={() => void onRetry()}>{t('retry')}</Button>
    </Callout>
  )
}
