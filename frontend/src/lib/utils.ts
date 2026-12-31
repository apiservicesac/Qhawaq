import { clsx, type ClassValue } from 'clsx'
import { extendTailwindMerge } from 'tailwind-merge'

// The sizes of src/index.css, so a size and a color on the same element are not merged away.
const TEXT = ['note', 'meta', 'small', 'body', 'lead', 'heading', 'dialog', 'brand', 'title-sm', 'title'].map(size => `ui-${size}`)
const SPACING = ['control', 'control-sm', 'field', 'icon-button', 'icon', 'icon-sm', 'rail', 'topbar', 'topbar-phone', 'timeline']
const twMerge = extendTailwindMerge({ extend: { theme: { spacing: SPACING, radius: ['tile'], text: TEXT } } })

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}
