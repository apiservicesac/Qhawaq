import { useTranslation } from 'react-i18next'

export default function PointPin() {
  const { t } = useTranslation('place')
  return (
    <svg viewBox="0 0 24 24" role="img" aria-label={t('chosen_point')} className="size-8.5 text-focus">
      <path d="M12 23c5-6 8-9.500 8-13.500a8 8 0 1 0-16 0C4 13.500 7 17 12 23z" fill="currentColor" stroke="#fff" strokeWidth="1.5" />
      <circle cx="12" cy="9.5" r="3" fill="#fff" />
    </svg>
  )
}
