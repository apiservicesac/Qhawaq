import { useTranslation } from 'react-i18next'
import { CodeXmlIcon } from 'lucide-react'
import { buttonVariants } from '@/components/button_variants'
import Page from '@/components/page'
import { GUIDE_URL, REPOSITORY_URL } from '@/lib/constants'
import DoorCard from '../components/door_card'
import { DOORS } from '../lib/constants'

export default function DevelopersPage() {
  const { t } = useTranslation('developers')
  return (
    <Page title={t('title')} description={t('description')} icon={CodeXmlIcon}>
      <div className="grid gap-5 wide:grid-cols-2">
        {DOORS.map(door => <DoorCard key={door.id} door={door} />)}
      </div>
      <section className="flex items-center justify-between gap-5 rounded-lg border border-border bg-card px-4 py-4.5 max-shell:flex-col max-shell:items-stretch shell:px-6">
        <p className="text-ui-small"><strong className="font-semibold">{t('license')}</strong> {t('limit')}</p>
        <div className="flex gap-3 max-shell:grid max-shell:grid-cols-2">
          <a href={GUIDE_URL} target="_blank" rel="noreferrer" className={buttonVariants({ variant: 'secondary' })}>{t('read_guide')}</a>
          <a href={REPOSITORY_URL} target="_blank" rel="noreferrer" className={buttonVariants()}>{t('see_code')}</a>
        </div>
      </section>
    </Page>
  )
}
