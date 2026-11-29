import fs from 'node:fs';
import path from 'node:path';

import { describe, expect, it } from 'vitest';

/**
 * Guard estrutural do F02.1: toda rota de API que le a identidade do usuario
 * precisa comparar a versao do token com `User.tokenVersion`.
 *
 * O proxy (`src/proxy.ts`) so confere a ASSINATURA do JWT e injeta `x-user-id`,
 * `x-user-role` e `x-token-version`; ele nao consulta o banco. Quem recusa a
 * sessao emitida antes de uma troca de senha ou revogacao e o `requireAuth` /
 * `requireAdmin` / `requireStudent` de `src/lib/auth-guard.ts`. Rota que le
 * `x-user-id` cru, ou decodifica o JWT por `getPayloadFromRequest` / `verifyJWT`
 * sem passar pelo guard, aceita token revogado ate ele expirar.
 *
 * Ofensor: `route.ts` sob `src/app/api/` que contem um leitor de identidade e
 * nenhuma chamada de guard. Comentarios nao contam (sao removidos antes).
 */

const API_DIR = path.resolve(process.cwd(), 'src/app/api');

/**
 * Um leitor para cada nome de `INTERNAL_HEADERS` de `src/proxy.ts`
 * (`x-user-id`, `x-user-role`, `x-token-version`) mais a decodificacao direta
 * do JWT. Rota que autoriza so por `x-user-role` cru tambem aceita token
 * revogado.
 */
const IDENTITY_READERS = [/['"]x-user-id['"]/, /['"]x-user-role['"]/, /['"]x-token-version['"]/, /\bgetPayloadFromRequest\(/, /\bverifyJWT\(/];
const GUARD_CALLS = /\b(requireAuth|requireAdmin|requireStudent)\(/;

/**
 * Comparacao propria da versao, exigida das entradas `comparaPropria` da
 * allowlist: sem ela a entrada vira ofensora (allowlist nao e salvo-conduto).
 */
const OWN_VERSION_COMPARISON = /\.tokenVersion\s*!==\s*payload\.version/;

type AllowEntry = { motivo: string; comparaPropria: boolean };

/** Paths relativos a `src/app/api/`. Cada entrada com motivo de uma linha. */
const ALLOWLIST: Record<string, AllowEntry> = {
  'v1/privacy/data-requests/route.ts': {
    motivo: 'prefixo publico (DSR anonimo): o proxy nao injeta headers; resolveAuthenticatedUser compara a versao no banco',
    comparaPropria: true,
  },
  'v1/privacy/data-requests/[id]/download/route.ts': {
    motivo: 'prefixo publico (download anonimo por token): resolveAuthenticatedUserId compara a versao no banco',
    comparaPropria: true,
  },
  'v1/content/[id]/notes/route.ts': {
    motivo: 'sob o prefixo publico /api/v1/content: o proxy nao injeta headers; a rota compara a versao do JWT no banco',
    comparaPropria: true,
  },
  'v1/auth/cookie-consent/route.ts': {
    motivo: 'prefixo publico de src/proxy.ts: o proxy remove x-user-id/x-user-role/x-token-version e nao os injeta; a leitura e ramo morto, rota sempre anonima (fingerprint)',
    comparaPropria: false,
  },
};

function stripComments(source: string): string {
  return source.replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '');
}

function listRouteFiles(dir: string): string[] {
  return (fs.readdirSync(dir, { recursive: true }) as string[])
    .filter((rel) => path.basename(rel) === 'route.ts')
    .map((rel) => rel.split(path.sep).join('/'))
    .sort();
}

const routes = listRouteFiles(API_DIR);

function read(rel: string): string {
  return stripComments(fs.readFileSync(path.join(API_DIR, rel), 'utf8'));
}

const PROXY_FILE = path.resolve(process.cwd(), 'src/proxy.ts');

/**
 * Literais de `const PUBLIC_API_PATHS = [ ... ];` de `src/proxy.ts`, lidos como
 * texto (comentarios de linha e de bloco removidos antes).
 */
function readPublicApiPaths(): string[] {
  const proxy = fs.readFileSync(PROXY_FILE, 'utf8');
  const start = proxy.indexOf('const PUBLIC_API_PATHS = [');
  if (start === -1) return [];
  const end = proxy.indexOf('];', start);
  const block = proxy
    .slice(start, end === -1 ? undefined : end)
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/(^|\s)\/\/.*$/gm, '$1');
  return [...block.matchAll(/['"]([^'"]+)['"]/g)].map((m) => m[1]);
}

/** `url` e igual a um literal publico ou fica sob `literal + '/'`. */
function isUnderPublicPrefix(url: string, publicPaths: string[]): boolean {
  return publicPaths.some((p) => url === p || url.startsWith(p + '/'));
}

const HANDLER_EXPORT = /^export (?:async function|function|const) (GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)\b/gm;

function hasIdentityReader(text: string): boolean {
  return IDENTITY_READERS.some((re) => re.test(text));
}

/**
 * Regra por handler exportado. Recebe o fonte JA sem comentarios e devolve os
 * sufixos ofensores (`METODO` ou `preambulo`):
 * - segmento de um `export ... METODO` com leitor de identidade e sem guard;
 * - leitor no preambulo (helper local antes do primeiro export) e algum
 *   handler exportado sem guard.
 * Fonte sem nenhum `export ... METODO` (ex.: `export { handler as GET }`)
 * devolve lista vazia: fica so na regra por arquivo.
 */
function handlerOffenders(source: string): string[] {
  const starts = [...source.matchAll(HANDLER_EXPORT)].map((m) => ({ method: m[1], index: m.index ?? 0 }));
  if (starts.length === 0) return [];

  const preamble = source.slice(0, starts[0].index);
  const segments = starts.map((s, i) => ({
    method: s.method,
    text: source.slice(s.index, i + 1 < starts.length ? starts[i + 1].index : undefined),
  }));

  const offenders = segments
    .filter((seg) => hasIdentityReader(seg.text) && !GUARD_CALLS.test(seg.text))
    .map((seg) => seg.method);

  if (hasIdentityReader(preamble) && segments.some((seg) => !GUARD_CALLS.test(seg.text))) {
    offenders.push('preambulo');
  }
  return offenders;
}

describe('rotas de API autenticadas comparam tokenVersion (F02.1)', () => {
  it('varre ao menos uma rota de API', () => {
    expect(routes.length).toBeGreaterThan(0);
  });

  it('nenhuma rota le identidade sem requireAuth/requireAdmin/requireStudent', () => {
    const offenders = routes.filter((rel) => {
      if (rel in ALLOWLIST) return false;
      const src = read(rel);
      return IDENTITY_READERS.some((re) => re.test(src)) && !GUARD_CALLS.test(src);
    });

    expect(offenders, `rotas sem guarda de tokenVersion:\n${offenders.join('\n')}`).toEqual([]);
  });

  it('nenhum handler exportado le identidade sem guard (regra por handler)', () => {
    const offenders = routes
      .filter((rel) => !(rel in ALLOWLIST))
      .flatMap((rel) => handlerOffenders(read(rel)).map((suffix) => `${rel}#${suffix}`));

    expect(offenders, `handlers sem guarda de tokenVersion:\n${offenders.join('\n')}`).toEqual([]);
  });

  it('regra por handler: guard em um handler nao isenta outro do mesmo arquivo', () => {
    // Fixtures inline: indentacao removida para o `^export` casar como num route.ts real.
    const fixture = (src: string) => stripComments(src.replace(/^[ \t]+/gm, ''));
    const umSemGuard = fixture(`
      import { requireAdmin } from '@/lib/auth-guard';
      export async function GET(request: NextRequest) {
        const auth = await requireAdmin(request);
        if (auth instanceof NextResponse) return auth;
        return ok(auth.id);
      }
      export async function POST(request: NextRequest) {
        const role = request.headers.get('x-user-role');
        return ok(role);
      }
    `);
    expect(handlerOffenders(umSemGuard)).toEqual(['POST']);

    const doisGuardados = fixture(`
      export async function GET(request: NextRequest) {
        const auth = await requireAuth(request);
        return ok(auth);
      }
      export const POST = async (request: NextRequest) => {
        const auth = await requireAdmin(request);
        return ok(auth);
      };
    `);
    expect(handlerOffenders(doisGuardados)).toEqual([]);

    const helperNoPreambulo = fixture(`
      function userIdOf(request: NextRequest) {
        return request.headers.get('x-user-id');
      }
      export async function GET(request: NextRequest) {
        const auth = await requireAuth(request);
        return ok(auth);
      }
      export async function DELETE(request: NextRequest) {
        return ok(userIdOf(request));
      }
    `);
    expect(handlerOffenders(helperNoPreambulo)).toEqual(['preambulo']);

    expect(handlerOffenders(`export { handler as GET } from '../outra/route';`)).toEqual([]);
  });

  it('entradas sem comparacao propria ficam sob um prefixo publico de src/proxy.ts', () => {
    const publicPaths = readPublicApiPaths();
    expect(publicPaths, 'PUBLIC_API_PATHS nao encontrado em src/proxy.ts').toContain('/api/v1/auth/cookie-consent');

    const foraDoPrefixo = Object.entries(ALLOWLIST)
      .filter(([, entry]) => !entry.comparaPropria)
      .map(([rel]) => rel)
      .filter((rel) => !isUnderPublicPrefix('/api/' + path.posix.dirname(rel), publicPaths));

    expect(foraDoPrefixo, `allowlist fora do prefixo publico do proxy:\n${foraDoPrefixo.join('\n')}`).toEqual([]);
    expect(isUnderPublicPrefix('/api/v1/auth/cookie-consent', publicPaths)).toBe(true);
    expect(isUnderPublicPrefix('/api/v1/sessions/bulk-cancel', publicPaths)).toBe(false);
  });

  it('toda entrada da allowlist existe e tem motivo', () => {
    for (const [rel, entry] of Object.entries(ALLOWLIST)) {
      expect(routes, `allowlist aponta para rota inexistente: ${rel}`).toContain(rel);
      expect(entry.motivo.trim().length).toBeGreaterThan(0);
    }
  });

  it('entradas comparaPropria de fato comparam a versao do token com o banco', () => {
    const semComparacao = Object.entries(ALLOWLIST)
      .filter(([, entry]) => entry.comparaPropria)
      .map(([rel]) => rel)
      .filter((rel) => routes.includes(rel) && !OWN_VERSION_COMPARISON.test(read(rel)));

    expect(semComparacao, `allowlist sem comparacao propria:\n${semComparacao.join('\n')}`).toEqual([]);
  });
});
