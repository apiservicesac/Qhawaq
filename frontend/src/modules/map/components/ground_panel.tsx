import { useTranslation } from 'react-i18next'
import FloatingPanel from '@/components/floating_panel'
import { GROUNDS, LIMITS } from '../lib/constants'
import GroundOption from './ground_option'
import LimitOption from './limit_option'

export default function GroundPanel({ onClose }: { onClose: () => void }) {
  const { t } = useTranslation('map')
  return (
    <FloatingPanel label={t('ground')} onClose={onClose} className="shell:right-19 shell:top-4 shell:w-78">
      <fieldset>
        <legend className="pb-2.5 text-ui-lead font-semibold">{t('ground')}</legend>
        <div className="grid grid-cols-3 gap-2.5">
          {GROUNDS.map(ground => <GroundOption key={ground} ground={ground} />)}
        </div>
      </fieldset>
      <h2 className="pb-0.5 pt-4.5 text-ui-lead">{t('limits')}</h2>
      {LIMITS.map(limit => <LimitOption key={limit} limit={limit} />)}
      <p className="pt-1 text-ui-note text-muted-foreground">{t('limits_hint')}</p>
    </FloatingPanel>
  )
}
