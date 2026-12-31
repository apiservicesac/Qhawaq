import { apiMessage } from '@/lib/api'
import i18next from '@/lib/i18n'
import { useToastStore } from '@/stores/toast_store'

export function toast(title: string, description?: string) {
  useToastStore.getState().show({ title, description, failed: false })
}

export function toastFailure(title: string, error: Error) {
  useToastStore.getState().show({ title, description: apiMessage(error, i18next.t('common:network_error')), failed: true })
}
