import { Outlet, ScrollRestoration, useLocation } from 'react-router-dom'
import PhoneHeader from './phone_header'
import Rail from './rail'
import Topbar from './topbar'

// The phone header starts over in each address: what was open in it, the menu or the search, has done its work.
export default function AppLayout() {
  const { key } = useLocation()
  return (
    <div className="grid min-h-dvh grid-cols-[minmax(0,1fr)] bg-background shell:grid-cols-[var(--spacing-rail)_minmax(0,1fr)]">
      <Rail />
      <div className="flex min-w-0 flex-col">
        <Topbar />
        <PhoneHeader key={key} />
        <Outlet />
      </div>
      <ScrollRestoration />
    </div>
  )
}
