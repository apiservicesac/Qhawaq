import i18next, { translateIn } from '@/lib/i18n'

// NASA may add a category: until it has a text here, its own name is shown.
export function categoryName(category: string): string {
  return i18next.exists(`satellite:categories.${category}`) ? translateIn('satellite')(`categories.${category}`) : category
}
