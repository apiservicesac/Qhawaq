import { CodeXmlIcon, GlobeIcon, LayersIcon, SparklesIcon } from 'lucide-react'
import { env } from '@/config/env'

export const DOORS = [
  { id: 'api',        icon: CodeXmlIcon,  code: `curl "${env.API_BASE}/v1/place\n  ?latitude=-5.19&longitude=-80.63"` },
  { id: 'assistants', icon: SparklesIcon, code: `claude mcp add --transport http\n  qhawaq ${env.API_BASE}/mcp` },
  { id: 'tiles',      icon: LayersIcon,   code: `${env.TILES_BASE}/hazards\n  /{z}/{x}/{y}?kind=gully` },
  { id: 'services',   icon: GlobeIcon,    code: `${env.GEOSERVER_BASE}\n  /qhawaq/wms` },
] as const
