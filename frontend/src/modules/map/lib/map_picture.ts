const FOOT = 64
const MARGIN = 16

interface PictureText {
  title: string
  note:  string
}

// The map with a strip below that says what it shows, so the picture explains itself away from the page.
export function drawMapPicture(map: HTMLCanvasElement, { title, note }: PictureText): HTMLCanvasElement {
  const picture = document.createElement('canvas')
  const ratio = map.width / map.clientWidth
  picture.width = map.width
  picture.height = map.height + FOOT * ratio
  const context = picture.getContext('2d')
  if (!context) throw new Error('This browser cannot draw pictures')
  context.fillStyle = '#FFFFFF'
  context.fillRect(0, 0, picture.width, picture.height)
  context.drawImage(map, 0, 0)
  context.scale(ratio, ratio)
  const widest = map.clientWidth - MARGIN * 2
  context.fillStyle = '#151D28'
  context.font = '700 17px Inter, sans-serif'
  context.fillText(title, MARGIN, map.clientHeight + 27, widest)
  context.fillStyle = '#465569'
  context.font = '400 13px Inter, sans-serif'
  context.fillText(note, MARGIN, map.clientHeight + 49, widest)
  return picture
}
