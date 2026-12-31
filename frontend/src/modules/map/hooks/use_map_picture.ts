import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { saveFile } from '@/lib/files'
import { SOURCE_NOTE } from '../lib/constants'
import { drawMapPicture } from '../lib/map_picture'
import { useMapState } from './use_map_state'
import { useTimeline } from './use_timeline'

const shownSources = () => [...document.querySelectorAll(`#${SOURCE_NOTE} > span`)].map(source => source.textContent).join(', ')

export function useMapPicture() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  const { layer } = useMapState()
  const { day, hour } = useTimeline().current
  const format = useFormat()
  const when = hour === null ? format.dayWithYear(day) : t('at_hour', { day: format.dayWithYear(day), hour: `${String(hour).padStart(2, '0')}:00` })
  return () => {
    // The browser empties the canvas after each frame, so it is copied while one is being drawn.
    map?.once('render', () => {
      const picture = drawMapPicture(map.getCanvas(), { title: `Qhawaq. ${t(`names.${layer}`)}, ${when}`, note: shownSources() })
      picture.toBlob(content => { if (content) saveFile(content, `qhawaq_${layer}_${day}.png`) })
    })
    map?.triggerRepaint()
  }
}
