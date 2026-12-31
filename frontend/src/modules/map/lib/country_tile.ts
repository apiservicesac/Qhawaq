import { VectorTile } from '@mapbox/vector-tile'
import ky from 'ky'
import { PbfReader } from 'pbf'
import { env } from '@/config/env'
import { COUNTRY_TILE } from './constants'

const { zoom, column, row } = COUNTRY_TILE

export interface CountryShape {
  properties: Record<string, unknown>
  // Corners in the world of Web Mercator, from 0 to 1.
  rings:      [number, number][][]
}

// The shapes of a set of tiles over the whole country, to draw them small.
export async function readCountryTile(tiles: string, layerName: string, query = ''): Promise<CountryShape[]> {
  const content = await ky.get(`${env.TILES_BASE}/${tiles}/${zoom}/${column}/${row}${query}`).arrayBuffer()
  const layer = new VectorTile(new PbfReader(content)).layers[layerName]
  if (!layer) return []
  return Array.from({ length: layer.length }, (_, index) => layer.feature(index)).map(feature => ({
    properties: feature.properties,
    rings:      feature.loadGeometry().map(ring => ring.map(({ x, y }): [number, number] => [
      (column + x / layer.extent) / 2 ** zoom, (row + y / layer.extent) / 2 ** zoom,
    ])),
  }))
}
