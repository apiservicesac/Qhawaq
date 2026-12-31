const RELEASE_DELAY_MS = 30_000

// Some browsers drop a download whose address is released before it starts.
export function saveFile(content: Blob, name: string) {
  const address = URL.createObjectURL(content)
  const link = document.createElement('a')
  link.href = address
  link.download = name
  document.body.append(link)
  link.click()
  link.remove()
  window.setTimeout(() => URL.revokeObjectURL(address), RELEASE_DELAY_MS)
}
