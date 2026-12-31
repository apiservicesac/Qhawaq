import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { MenuIcon, SearchIcon, XIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import Logo from '@/components/logo'
import { Slot } from '@/core'
import { SHELL_SEARCH_SLOT } from '../lib/constants'
import PhoneMenu from './phone_menu'

type Opened = 'menu' | 'search' | null

export default function PhoneHeader() {
  const { t } = useTranslation('shell')
  const [opened, setOpened] = useState<Opened>(null)
  const close = () => setOpened(null)
  return (
    <header className="sticky top-0 z-40 flex h-topbar-phone shrink-0 items-center justify-between border-b border-edge bg-card pl-4 pr-2 shell:hidden">
      {opened === 'search'
        ? <div className="mr-1 min-w-0 flex-1"><Slot name={SHELL_SEARCH_SLOT} /></div>
        : (
          <span className="flex items-center gap-2.5 text-ui-dialog font-bold tracking-tight">
            <Logo className="size-8.5" />Qhawaq
          </span>
        )}
      <div className="flex">
        {opened === null && <IconButton icon={SearchIcon} label={t('search')} onClick={() => setOpened('search')} />}
        {opened === null
          ? <IconButton icon={MenuIcon} label={t('open_menu')} onClick={() => setOpened('menu')} />
          : <IconButton icon={XIcon} label={t('close')} onClick={close} />}
      </div>
      {opened === 'menu' && <PhoneMenu />}
    </header>
  )
}
