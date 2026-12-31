import { useTranslation } from 'react-i18next'
import Button from '@/components/button'
import PanelHeader from '@/components/panel_header'
import SegmentedControl from '@/components/segmented_control'
import { useMapState } from '@/modules/map'
import { useMeasureText } from '../hooks/use_measure_text'
import { FEWEST_POINTS } from '../lib/constants'
import { useMeasureStore } from '../stores/measure_store'

export default function MeasureCard() {
  const { t } = useTranslation('measure')
  const { panel, closePanel } = useMapState()
  const { mode, points, finished, setMode, undo, clear, finish } = useMeasureStore()
  const { value, hint } = useMeasureText()
  if (panel !== 'measure') return null
  return (
    <section aria-label={t('title')}
      className="absolute z-20 border border-border bg-card p-4 shadow-overlay max-shell:inset-x-0 max-shell:bottom-0 max-shell:rounded-t-xl shell:right-19 shell:top-4 shell:w-78 shell:rounded-lg">
      <PanelHeader title={t('title')} closeLabel={t('close')} onClose={closePanel} />
      <SegmentedControl label={t('what')} value={mode} onChange={setMode} className="mt-2"
        options={[{ value: 'distance', label: t('distance') }, { value: 'area', label: t('area') }]} />
      <p aria-live="polite" className="pt-3 text-ui-title font-semibold tabular-nums">{value}</p>
      <p className="pb-3 text-ui-meta text-muted-foreground">{hint}</p>
      <div className="grid grid-cols-2 gap-2">
        <Button variant="secondary" size="small" disabled={points.length === 0} onClick={undo}>{t('undo')}</Button>
        <Button variant="secondary" size="small" disabled={points.length === 0} onClick={clear}>{t('clear')}</Button>
        <Button size="small" disabled={points.length < FEWEST_POINTS[mode]} onClick={finished ? clear : finish} className="col-span-2">
          {finished ? t('again') : t('finish')}
        </Button>
      </div>
    </section>
  )
}
