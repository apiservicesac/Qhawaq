// "35 km al SO de Sancos, Huanca Sancos - Ayacucho" says too much for a row.
export function shortReference(reference: string): string {
  const department = reference.split(' - ').at(-1) ?? ''
  const near = reference.split(',')[0].split(' - ')[0]
  return department && department !== near ? `${near}, ${department}` : near
}
