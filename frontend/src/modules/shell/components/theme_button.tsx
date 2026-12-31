import { useTranslation } from 'react-i18next'
import { MoonIcon, SunIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import { useThemeStore } from '@/stores/theme_store'

export default function ThemeButton() {
  const { t } = useTranslation('shell')
  const { theme, setTheme } = useThemeStore()
  return theme === 'dark'
    ? <IconButton icon={SunIcon} label={t('use_light')} onClick={() => setTheme('light')} className="size-11.5 text-primary" />
    : <IconButton icon={MoonIcon} label={t('use_dark')} onClick={() => setTheme('dark')} className="size-11.5 text-primary" />
}
