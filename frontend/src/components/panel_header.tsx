import type * as React from 'react'
import { XIcon } from 'lucide-react'
import IconButton from './icon_button'

export default function PanelHeader({ title, description, closeLabel, closeIcon = XIcon, onClose }: {
  title: string; description?: string; closeLabel: string; closeIcon?: React.ElementType; onClose: () => void
}) {
  return (
    <header className="flex justify-between gap-2">
      <div className="min-w-0">
        <h2 className="text-ui-dialog">{title}</h2>
        {description && <p className="text-ui-meta text-muted-foreground">{description}</p>}
      </div>
      <IconButton icon={closeIcon} label={closeLabel} onClick={onClose} className="-mr-2 -mt-1.5" />
    </header>
  )
}
