import { createFormat } from '@/lib/format'
import { useLanguage } from './use_language'

export function useFormat() {
  return createFormat(useLanguage())
}
