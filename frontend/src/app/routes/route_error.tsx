import { useTranslation } from 'react-i18next'
import { TriangleAlertIcon } from 'lucide-react'
import Button from '@/components/button'
import EmptyState from '@/components/empty_state'

export function RouteError() {
  const { t } = useTranslation()
  return (
    <main className="grid min-h-96 place-items-center p-4">
      <EmptyState icon={TriangleAlertIcon} title={t('page_failed.title')} description={t('page_failed.description')}
        action={<Button onClick={() => window.location.reload()}>{t('page_failed.reload')}</Button>} />
    </main>
  )
}
