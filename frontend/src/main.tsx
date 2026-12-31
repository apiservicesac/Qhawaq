import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import '@/lib/i18n'
import { App } from '@/App'
import { bootstrap } from '@/app/bootstrap'
import { buildRouter } from '@/app/router'

bootstrap()

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App router={buildRouter()} />
  </StrictMode>,
)
