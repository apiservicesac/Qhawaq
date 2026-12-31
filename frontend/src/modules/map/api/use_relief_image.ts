import { useQuery } from '@tanstack/react-query'
import { loadImage } from '@/lib/images'

export function useReliefImage() {
  return useQuery({ queryKey: ['relief_image'], staleTime: Infinity, queryFn: () => loadImage('/map/relief.jpg') })
}
