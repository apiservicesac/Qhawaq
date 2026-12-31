import type { Api } from '@/lib/api.schemas'
import type { DateRange } from '@/lib/date_range'

export type Dataset = Api<'DatasetResponse'>
export type FileFormat = Api<'FileFormat'>

export interface DownloadRequest extends DateRange {
  datasets: string[]
  format:   FileFormat
  place?:   string
  polygon?: string
}
