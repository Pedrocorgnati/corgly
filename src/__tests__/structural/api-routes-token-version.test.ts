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

const IDENTITY_READERS = [/['"]x-user-id['"]/, /\bgetPayloadFromRequest\(/, /\bverifyJWT\(/];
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
    motivo: 'rota publica com identidade OPCIONAL (consentimento LGPD de visitante): semantica pendente do operador',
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
