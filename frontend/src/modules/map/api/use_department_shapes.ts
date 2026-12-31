import { useQuery } from '@tanstack/react-query'
import { readCountryTile } from '../lib/country_tile'

export function useDepartmentShapes() {
  return useQuery({ queryKey: ['department_shapes'], staleTime: Infinity, queryFn: () => readCountryTile('boundaries', 'departments') })
}
