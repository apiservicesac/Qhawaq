import { create } from 'zustand'

export interface ShownToast {
  title:        string
  description?: string
  failed:       boolean
}

interface ToastStore {
  shown:  (ShownToast & { id: number }) | null
  show:   (toast: ShownToast) => void
  close:  () => void
}

export const useToastStore = create<ToastStore>()(set => ({
  shown: null,
  show:  toast => set(state => ({ shown: { ...toast, id: (state.shown?.id ?? 0) + 1 } })),
  close: () => set({ shown: null }),
}))
