import * as Toast from '@radix-ui/react-toast'
import { XIcon } from 'lucide-react'
import { useTranslation } from 'react-i18next'
import { TOAST_MS } from '@/lib/constants'
import { cn } from '@/lib/utils'
import { useToastStore } from '@/stores/toast_store'
import IconButton from './icon_button'

export function Toaster() {
  const { t } = useTranslation()
  const shown = useToastStore(state => state.shown)
  const close = useToastStore(state => state.close)
  return (
    <Toast.Provider label={t('notices')} duration={TOAST_MS}>
      {shown && (
        <Toast.Root key={shown.id} onOpenChange={open => { if (!open) close() }}
          className={cn('flex items-start gap-3 rounded-lg border p-2 pl-4 shadow-overlay',
            shown.failed ? 'border-danger bg-danger-light text-danger' : 'border-border bg-card')}>
          <div className="min-w-0 flex-1 py-2">
            <Toast.Title className="font-semibold">{shown.title}</Toast.Title>
            {shown.description && <Toast.Description className="text-ui-small">{shown.description}</Toast.Description>}
          </div>
          <Toast.Close asChild><IconButton icon={XIcon} label={t('close')} /></Toast.Close>
        </Toast.Root>
      )}
      <Toast.Viewport className="fixed left-1/2 top-4 z-50 w-[min(420px,calc(100vw-32px))] -translate-x-1/2" />
    </Toast.Provider>
  )
}
