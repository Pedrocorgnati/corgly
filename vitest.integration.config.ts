import { defineConfig } from 'vitest/config'
import type { Plugin } from 'vite'
import path from 'path'

// Mesmo stub de `vitest.config.ts`: o vitest nao executa o loader de imagem do
// Next, entao `import capa from './cover.webp'` (catalogo de ebooks) precisa
// virar um objeto `StaticImageData` sintetico para os testes de integracao que
// importam o catalogo.
function staticImageWebp(): Plugin {
  return {
    name: 'corgly:static-image-webp',
    enforce: 'pre',
    load(id) {
      const file = id.split('?')[0]
      if (!file.endsWith('.webp')) return null
      const src = `/_test/${path.basename(file)}`
      return `export default ${JSON.stringify({ src, width: 800, height: 1200 })}`
    },
  }
}

/**
 * Vitest config exclusivo para testes de integração.
 * Executa com banco de dados real — requer DATABASE_URL_TEST configurado.
 *
 * Uso:
 *   bun run test:integration
 *   DATABASE_URL_TEST=mysql://... bun run test:integration
 */
export default defineConfig({
  plugins: [staticImageWebp()],
  test: {
    environment: 'node',
    globals: true,
    include: ['src/test/integration/**/*.test.ts'],
    setupFiles: ['src/test/integration/setup.ts'],
    pool: 'forks',
    poolOptions: {
      forks: {
        singleFork: true, // Execução sequencial — testes compartilham banco
      },
    },
    testTimeout: 30_000,
    hookTimeout: 60_000,
    reporters: ['verbose'],
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
      // `server-only` lanca fora de um React Server Component. Em producao (RSC)
      // ele resolve para um no-op via condicao `react-server`; o vitest nao seta
      // essa condicao, entao apontamos para o mesmo stub vazio usado pelo
      // `vitest.config.ts` para permitir a coleta dos testes de integracao que
      // atravessam `src/lib/prisma.ts`, `src/lib/auth-guard.ts` e afins.
      'server-only': path.resolve(__dirname, './node_modules/server-only/empty.js'),
    },
  },
})
