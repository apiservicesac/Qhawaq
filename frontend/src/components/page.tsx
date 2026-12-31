import type * as React from 'react'
import TitleBand from './title_band'

export default function Page({ title, description, icon, children }: {
  title: string; description: string; icon: React.ElementType; children: React.ReactNode
}) {
  return (
    <>
      <title>{`${title} | Qhawaq`}</title>
      <TitleBand title={title} description={description} icon={icon} />
      <main className="grid gap-5 px-4 py-5 shell:px-10 shell:pb-10 shell:pt-7">{children}</main>
    </>
  )
}
