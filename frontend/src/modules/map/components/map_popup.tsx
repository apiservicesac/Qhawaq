import type * as React from 'react'
import { Popup } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { XIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import type { MapPoint } from '../types/map.types'

export default function MapPopup({ point, title, onClose, children }: {
  point: MapPoint; title: string; onClose: () => void; children: React.ReactNode
}) {
  const { t } = useTranslation()
  return (
    <Popup {...point} offset={14} maxWidth="300px" closeButton={false} closeOnClick={false} onClose={onClose}>
      <div className="flex items-start gap-1 p-1 pl-3.5 font-sans text-ui-small text-foreground">
        <div className="min-w-44 py-2">
          <p className="font-semibold leading-tight">{title}</p>
          <div className="pt-1 text-ui-meta text-muted-foreground">{children}</div>
        </div>
        <IconButton icon={XIcon} label={t('close')} onClick={onClose} />
      </div>
    </Popup>
  )
}
