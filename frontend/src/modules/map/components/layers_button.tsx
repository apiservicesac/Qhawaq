import { useTranslation } from 'react-i18next'
import { LayersIcon } from 'lucide-react'
import Button from '@/components/button'

export default function LayersButton({ onOpen }: { onOpen: () => void }) {
  const { t } = useTranslation('map')
  return (
    <Button icon={LayersIcon} onClick={onOpen} className="absolute bottom-4 left-4 z-10 shadow-overlay shell:hidden">{t('layers')}</Button>
  )
}
