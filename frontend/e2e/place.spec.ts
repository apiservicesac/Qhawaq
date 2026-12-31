import { expect, test } from './recorded_api'

test('finds a place, opens its card and reads its history', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('combobox')).toBeVisible()
  await page.keyboard.press('Control+k')
  await page.keyboard.type('piura')
  await expect(page.getByRole('option', { name: 'Piura Distrito, Piura, Piura' })).toBeVisible()
  await page.keyboard.press('ArrowDown')
  await page.keyboard.press('ArrowDown')
  await page.keyboard.press('Enter')

  const card = page.getByRole('complementary', { name: 'Ficha del lugar' })
  await expect(card.getByRole('heading', { name: 'Piura' })).toBeVisible()
  await expect(card.getByText('Nivel 4 de 4')).toBeVisible()
  await expect(card.getByText('Sube a 3 el 2 ene')).toBeVisible()

  await card.getByRole('link', { name: 'Ver historial' }).click()
  await expect(page.getByRole('heading', { name: 'Historial de Piura' })).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Miércoles 30 de diciembre' })).toBeVisible()
  await expect(page.getByRole('listitem')).toHaveCount(4)
  await page.getByText('Peligros', { exact: true }).click()
  await expect(page.getByRole('listitem')).toHaveCount(3)

  await page.getByRole('button', { name: 'martes 29 dic, 2 eventos' }).click()
  await expect(page.getByRole('heading', { name: 'Martes 29 de diciembre' })).toBeVisible()
  await page.getByRole('button', { name: 'domingo 27 dic, 0 eventos' }).click()
  await expect(page.getByText('Sin registros')).toBeVisible()

  await page.getByRole('link', { name: 'Volver a la ficha' }).click()
  await expect(card).toBeVisible()
})

test('says when a point is outside the country', async ({ page }) => {
  await page.route('**/v1/place?**', route => route.fulfill({ status: 404, json: { code: 'outside_peru', detail: '' } }))
  await page.goto('/?latitude=-20&longitude=-60')
  await expect(page.getByText('Fuera del Perú')).toBeVisible()
})

test('offers to try again when the server does not answer', async ({ page }) => {
  await page.route('**/v1/place?**', route => route.abort())
  await page.goto('/?latitude=-5.19&longitude=-80.63')
  await expect(page.getByText('No hay respuesta del servidor. Revise su conexión.')).toBeVisible()
  await page.unroute('**/v1/place?**')
  await page.getByRole('button', { name: 'Volver a intentar' }).click()
  await expect(page.getByRole('heading', { name: 'Piura' })).toBeVisible()
})
