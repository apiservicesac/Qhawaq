import ky, { HTTPError, isHTTPError } from 'ky'
import { env } from '@/config/env'
import i18next, { translateIn } from '@/lib/i18n'

export const API_PREFIX = `${env.API_BASE}/v1`

export const api = ky.create({
  prefix: API_PREFIX,
  retry:  0,
  hooks: {
    beforeError: [
      ({ error }) => {
        if (isHTTPError(error)) {
          const refusal = error.data as { code?: string } | null
          if (refusal?.code && i18next.exists(`errors:${refusal.code}`)) error.message = translateIn('errors')(refusal.code)
        }
        return error
      },
    ],
  },
})

export function statusOf(error: Error): number | null {
  return error instanceof HTTPError ? error.response.status : null
}

export function apiMessage(error: Error, fallback: string): string {
  return isHTTPError(error) ? error.message : fallback
}
