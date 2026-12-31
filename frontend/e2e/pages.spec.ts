import { expect, test } from './recorded_api'

test('downloads a dataset of a place', async ({ page }) => {
  await page.goto('/downloads')
  await page.getByRole('button', { name: 'Lugar: Todo el Perú' }).click()
  await page.getByRole('combobox').last().fill('piura')
  await page.getByRole('option').first().click()
  await expect(page).toHaveURL(/place=20$/)
  const asked = page.waitForRequest(/downloads\/earthquakes\?.*place=20/)
  const file = page.waitForEvent('download')
  await page.getByRole('button', { name: 'Descargar Sismos' }).click()
  await asked
  expect((await file).suggestedFilename()).toBe('qhawaq_earthquakes_2026-12-29_2026-12-30.csv')
})

test('does not offer more days than a file can hold', async ({ page }) => {
  await page.goto('/downloads')
  await page.getByRole('button', { name: /^Fechas/ }).click()
  await page.getByLabel('Desde').fill('2026-10-01')
  await page.keyboard.press('Escape')
  await expect(page.getByRole('button', { name: 'Descargar Quebradas' })).toBeDisabled()
  await expect(page.getByRole('button', { name: 'Descargar Sismos' })).toBeEnabled()
})

test('shows the sources and the doors for developers', async ({ page }) => {
  await page.goto('/sources')
  await expect(page.getByRole('row')).toHaveCount(13)
  await page.getByRole('link', { name: 'Para programar' }).click()
  await expect(page.getByRole('heading', { level: 2 })).toHaveCount(4)
})

test('changes the language and the theme, and remembers them', async ({ page }) => {
  await page.goto('/sources')
  await page.getByRole('button', { name: 'Cambiar a inglés' }).click()
  await page.getByRole('button', { name: 'Dark theme' }).click()
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Sources' })).toBeVisible()
  await expect(page.locator('html')).toHaveClass('dark')
  await expect(page.locator('html')).toHaveAttribute('lang', 'en')
})
