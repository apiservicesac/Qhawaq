// The examples break only to be read: an address goes on without a gap, a command with one.
export function onOneLine(code: string): string {
  return code.replace(/\n\s+(?=[/?])/g, '').replace(/\n\s+/g, ' ')
}
