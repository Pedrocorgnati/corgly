import { describe, it, expect } from 'vitest'
import fs from 'node:fs'
import path from 'node:path'

/**
 * Pagina estatica de corgly.app (D43, C03): servida fora do Next ate a
 * plataforma existir. O aceite e mecanico: autocontida (sem recurso externo,
 * sem script, sem asset do Next) e sem preco, que e da Fase 5 (A10).
 */
const PAGE_PATH = path.resolve(process.cwd(), 'public-static/corgly-app/index.html')
const CONTACT = 'support@corgly.app'

function readPage(): string {
  return fs.readFileSync(PAGE_PATH, 'utf-8')
}

describe('pagina estatica de corgly.app', () => {
  it('existe fora de public/ e do src/app/', () => {
    expect(fs.existsSync(PAGE_PATH)).toBe(true)
    expect(PAGE_PATH.includes(`${path.sep}public${path.sep}`)).toBe(false)
  })

  it('e um documento HTML completo com charset, lang e titulo Corgly', () => {
    const html = readPage()
    expect(html.trimStart().toLowerCase().startsWith('<!doctype html>')).toBe(true)
    expect(html).toMatch(/<meta\s+charset=["']?utf-8["']?/i)
    expect(html).toMatch(/<html[^>]*\slang=["'][a-z]{2}(-[A-Za-z]{2})?["']/i)
    const title = html.match(/<title>([^<]*)<\/title>/i)
    expect(title?.[1]).toContain('Corgly')
  })

  it('traz o contato confirmado como mailto', () => {
    expect(readPage()).toContain(`href="mailto:${CONTACT}"`)
  })

  it('e autocontida: sem script, folha externa, import, recurso remoto ou asset do Next', () => {
    const html = readPage()
    const forbidden: Array<[string, RegExp]> = [
      ['<script', /<script\b/i],
      ['<link stylesheet', /<link\b[^>]*stylesheet/i],
      ['<link href remoto', /<link\b[^>]*href=["']?(https?:)?\/\//i],
      ['@import', /@import\b/i],
      ['url(http)', /url\(\s*["']?(https?:)?\/\//i],
      ['src remoto', /\ssrc=["']?(https?:)?\/\//i],
      ['<img', /<img\b/i],
      ['@font-face', /@font-face\b/i],
      ['/_next/', /\/_next\//i],
    ]
    for (const [label, pattern] of forbidden) {
      expect(pattern.test(html), `encontrado: ${label}`).toBe(false)
    }
  })

  it('nao cita preco nem moeda (Fase 5, A10)', () => {
    const html = readPage()
    const forbidden: Array<[string, RegExp]> = [
      ['R$', /R\$/],
      ['US$', /US\$/],
      ['USD', /\bUSD\b/],
      ['BRL', /\bBRL\b/],
      ['EUR/€', /€|\bEUR\b/],
      ['$ numero', /\$\s*\d/],
      ['numero decimal + moeda', /\d+[.,]\d{2}\s*(reais|d[oó]lares|euros)/i],
      ['/mes', /\/\s*m[eê]s\b/i],
      ['por mes', /\bpor\s+m[eê]s\b/i],
      ['/month', /\/\s*month\b/i],
      ['per month', /\bper\s+month\b/i],
    ]
    for (const [label, pattern] of forbidden) {
      expect(pattern.test(html), `encontrado: ${label}`).toBe(false)
    }
  })
})
