import { expect, it } from 'vitest'
import { onOneLine } from './on_one_line'

it('joins an address and separates a command', () => {
  expect(onOneLine('curl "https://site/v1/place\n  ?latitude=1"')).toBe('curl "https://site/v1/place?latitude=1"')
  expect(onOneLine('claude mcp add\n  qhawaq https://site/mcp')).toBe('claude mcp add qhawaq https://site/mcp')
})
