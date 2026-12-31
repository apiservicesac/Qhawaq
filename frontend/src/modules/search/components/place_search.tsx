import { useId, useRef, useState, type KeyboardEvent } from 'react'
import { SearchIcon } from 'lucide-react'
import { useDismiss } from '@/hooks/use_dismiss'
import { useIsPhone } from '@/hooks/use_is_phone'
import { useSearch } from '../hooks/use_search'
import { useShortcut } from '../hooks/use_shortcut'
import type { FoundPlace } from '../types/search.types'
import SearchResults from './search_results'

export default function PlaceSearch({ label, placeholder, shortcut = false, byName = false, onChoose }: {
  label: string; placeholder: string; shortcut?: boolean; byName?: boolean; onChoose: (place: FoundPlace) => void
}) {
  const listId = useId()
  const isPhone = useIsPhone()
  const container = useRef<HTMLDivElement>(null)
  const input = useRef<HTMLInputElement>(null)
  const [text, setText] = useState('')
  const [open, setOpen] = useState(false)
  const [marked, setMarked] = useState(0)
  const search = useSearch(text, byName)
  const options: FoundPlace[] = search.point ? [search.point] : search.places
  const close = () => setOpen(false)
  useDismiss(container, open, close)
  useShortcut(input, shortcut)

  const choose = (place: FoundPlace) => {
    setText('')
    close()
    input.current?.blur()
    onChoose(place)
  }
  const onKeyDown = (event: KeyboardEvent) => {
    if (event.key === 'Enter' && options[marked]) {
      event.preventDefault()
      choose(options[marked])
    }
    if ((event.key === 'ArrowDown' || event.key === 'ArrowUp') && options.length > 0) {
      event.preventDefault()
      const step = event.key === 'ArrowDown' ? 1 : -1
      setMarked((marked + step + options.length) % options.length)
    }
  }

  return (
    <div ref={container} className="relative">
      <label className="flex h-field items-center gap-3 rounded-md border-[1.5px] border-input bg-card pl-4 pr-2.5 text-muted-foreground focus-within:outline-3 focus-within:outline-offset-1 focus-within:outline-primary">
        <SearchIcon className="size-5.5 shrink-0" strokeWidth={1.8} aria-hidden />
        <input ref={input} type="text" role="combobox" autoComplete="off" aria-label={label} placeholder={placeholder}
          autoFocus={shortcut && isPhone}
          aria-expanded={open} aria-controls={listId} aria-activedescendant={open && options[marked] ? `${listId}-${marked}` : undefined}
          value={text} onFocus={() => setOpen(true)} onKeyDown={onKeyDown}
          onChange={event => { setText(event.target.value); setMarked(0); setOpen(true) }}
          className="h-11 min-w-0 flex-1 bg-transparent text-foreground outline-none placeholder:text-muted-foreground" />
        {shortcut && <kbd className="rounded-sm bg-table-head px-2.5 py-1 font-sans text-ui-meta font-medium max-shell:hidden">Ctrl K</kbd>}
      </label>
      {open && text.trim() && (
        <SearchResults byName={byName} listId={listId} search={search} options={options} marked={marked} onMark={setMarked} onChoose={choose} />
      )}
    </div>
  )
}
