import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import path from 'path'
import type { Plugin } from 'vite'

/**
 * Em producao o Next entrega `import cover from './cover.webp'` como
 * StaticImageData (`{ src, width, height }`). O vitest usa o asset plugin do
 * Vite, que devolve so a URL em string, e `cover.src` vira undefined. Este
 * duble global devolve o mesmo formato para QUALQUER .webp, entao um ebook novo
 * no registro nao exige vi.mock da capa em cada teste que importa o catalogo.
 * Um vi.mock explicito no arquivo de teste continua tendo precedencia.
 */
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

export default defineConfig({
  plugins: [staticImageWebp(), react()],
  test: {
    environment: 'jsdom',
    globals: true,
    // `vitest.env-setup.ts` PRECISA vir primeiro: ele popula process.env antes
    // de qualquer import que atravesse `src/lib/env.ts` (que lanca na ausencia).
    setupFiles: ['./vitest.env-setup.ts', './vitest.setup.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'html'],
      exclude: [
        'node_modules/',
        'prisma/',
        '.next/',
        'src/test/',
        '**/*.d.ts',
        '**/*.config.*',
      ],
    },
    exclude: [
      'node_modules',
      '.next',
      'playwright/**',
      'e2e/**',
      'src/test/integration/**',
      'src/__tests__/integration/rate-limit.test.ts',
    ],
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
      // `server-only` lança fora de um React Server Component. Em produção (RSC)
      // ele resolve para um no-op via condição `react-server`; o vitest não seta
      // essa condição, então apontamos para o mesmo stub vazio para permitir o
      // unit test de route handlers / libs server-side.
      'server-only': path.resolve(__dirname, './node_modules/server-only/empty.js'),
    },
  },
})
