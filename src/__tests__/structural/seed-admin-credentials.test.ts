/**
 * Guard estrutural F02.2: credenciais do admin nunca literais nos scripts de seed.
 *
 * prisma/seed.ts e prisma/create-admin.ts precisam ler e-mail e senha do admin via
 * readAdminSeedCredentials (prisma/seed-env.ts). A regra e estrutural: nenhuma
 * chamada de hash com string literal e nenhum `email:` literal no trecho do admin.
 * As fixtures de aluno do seed.ts ficam fora (o trecho termina em `studentHash`).
 */
import fs from 'fs'
import path from 'path'
import { describe, expect, it } from 'vitest'

const ROOT = path.resolve(__dirname, '../../..')
const read = (rel: string) => fs.readFileSync(path.join(ROOT, rel), 'utf8')

const LITERAL_HASH = /hash\(\s*['"`]/
const LITERAL_EMAIL = /email:\s*['"`]/

function adminBlock(seed: string): string {
  const start = seed.indexOf('Admin user')
  const end = seed.indexOf('studentHash')
  expect(start, 'marcador "Admin user" ausente em prisma/seed.ts').toBeGreaterThanOrEqual(0)
  expect(end, '"studentHash" ausente depois do bloco admin').toBeGreaterThan(start)
  return seed.slice(start, end)
}

describe('credenciais do admin nos scripts de seed (F02.2)', () => {
  const seed = read('prisma/seed.ts')
  const createAdmin = read('prisma/create-admin.ts')

  it('os dois scripts usam readAdminSeedCredentials', () => {
    expect(seed).toMatch(/import\s*\{\s*readAdminSeedCredentials\s*\}\s*from\s*['"]\.\/seed-env['"]/)
    expect(createAdmin).toMatch(
      /import\s*\{\s*readAdminSeedCredentials\s*\}\s*from\s*['"]\.\/seed-env['"]/,
    )
    expect(seed).toMatch(/readAdminSeedCredentials\(\)/)
    expect(createAdmin).toMatch(/readAdminSeedCredentials\(\)/)
  })

  it('create-admin.ts nao tem senha nem e-mail literal', () => {
    expect(createAdmin).not.toMatch(LITERAL_HASH)
    expect(createAdmin).not.toMatch(LITERAL_EMAIL)
  })

  it('o bloco admin do seed.ts nao tem senha nem e-mail literal', () => {
    const block = adminBlock(seed)
    expect(block).not.toMatch(LITERAL_HASH)
    expect(block).not.toMatch(LITERAL_EMAIL)
  })

  it('as credenciais sao lidas antes da primeira escrita no banco do seed.ts', () => {
    const read = seed.indexOf('readAdminSeedCredentials()')
    const firstWrite = seed.search(/prisma\.\w+\.(upsert|create|createMany|update|delete)/)
    expect(read).toBeGreaterThanOrEqual(0)
    expect(read).toBeLessThan(firstWrite)
  })
})
