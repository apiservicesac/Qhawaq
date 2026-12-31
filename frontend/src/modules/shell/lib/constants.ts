import { CodeXmlIcon, DatabaseIcon, DownloadIcon, MapIcon } from 'lucide-react'

export const SHELL_SEARCH_SLOT = 'shell:search'

export const SECTIONS = [
  { id: 'map',        to: '/',           icon: MapIcon,      within: ['/', '/place'] },
  { id: 'downloads',  to: '/downloads',  icon: DownloadIcon, within: ['/downloads'] },
  { id: 'sources',    to: '/sources',    icon: DatabaseIcon, within: ['/sources'] },
  { id: 'developers', to: '/developers', icon: CodeXmlIcon,  within: ['/developers'] },
] as const
