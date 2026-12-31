import { create } from 'zustand'
import { THEME_KEY } from '@/lib/constants'

export type Theme = 'light' | 'dark'

interface ThemeStore {
  theme:    Theme
  setTheme: (theme: Theme) => void
}

const storedTheme = (): Theme => localStorage.getItem(THEME_KEY) === 'dark' ? 'dark' : 'light'

export const useThemeStore = create<ThemeStore>()(set => ({
  theme:    storedTheme(),
  setTheme: theme => {
    localStorage.setItem(THEME_KEY, theme)
    document.documentElement.classList.toggle('dark', theme === 'dark')
    set({ theme })
  },
}))
