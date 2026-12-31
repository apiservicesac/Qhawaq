import type * as React from 'react'
import BandHexagons from './band_hexagons'

export default function TitleBand({ title, description, icon: Icon }: {
  title: string; description: string; icon: React.ElementType
}) {
  return (
    <header className="relative flex min-h-28 items-center gap-3.5 overflow-hidden bg-band px-4 py-5 shell:min-h-34 shell:gap-4.5 shell:px-10">
      <BandHexagons className="max-shell:hidden" />
      <span className="grid size-12.5 shrink-0 place-items-center rounded-tile bg-primary text-primary-foreground shell:size-15">
        <Icon className="size-7" strokeWidth={1.8} aria-hidden />
      </span>
      <div className="relative min-w-0">
        <h1 className="text-ui-title-sm shell:text-ui-title">{title}</h1>
        <p className="mt-1 max-w-2xl text-subtle-foreground">{description}</p>
      </div>
    </header>
  )
}
