// The ubigeo carries where a place is: 200101 is a district of the province 2001, of the department 20.
export function placesAbove(code: string): string[] {
  return [4, 2].filter(length => length < code.length).map(length => code.slice(0, length))
}

export function placeLevel(code: string) {
  if (code.length === 6) return 'district'
  if (code.length === 4) return 'province'
  return code.length === 2 ? 'department' : 'coordinate'
}
