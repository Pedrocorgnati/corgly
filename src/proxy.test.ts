// @vitest-environment node
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';
import { NextRequest } from 'next/server';

const mockGetPayload = vi.hoisted(() => vi.fn());
const mockCheckRateLimit = vi.hoisted(() => vi.fn());

vi.mock('@/lib/auth', () => ({
  getPayloadFromRequest: mockGetPayload,
  apiResponse: (data: unknown, error: string | null = null, message: string | null = null) => ({
    data,
    error,
    message,
  }),
}));

vi.mock('@/lib/rate-limit', () => {
  const cfg = { maxRequests: 60, windowMs: 60_000 };
  return {
    RATE_LIMITS: {
      GENERAL: cfg,
      AUTH_LOGIN: cfg,
      AUTH_FORGOT: cfg,
      AUTH_REGISTER: cfg,
      AUTH_RESEND: cfg,
    },
    checkRateLimit: mockCheckRateLimit,
  };
});

import { proxy } from './proxy';
import { API } from '@/lib/constants/routes';

function req(path: string) {
  return new NextRequest(`http://localhost${path}`, { method: 'GET' });
}

function apiReq(path: string, method = 'GET') {
  return new NextRequest(`http://localhost${path}`, { method });
}

// O proxy repassa contexto via NextResponse.next({ request: { headers } }); o Next
// serializa cada override como `x-middleware-request-<header>` na resposta.
function forwarded(res: Response, header: string) {
  return res.headers.get(`x-middleware-request-${header}`);
}

const nowSec = () => Math.floor(Date.now() / 1000);

describe('proxy: gate de MFA admin (UI)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('anonimo em /admin/* -> 307 para login com redirectTo', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    const loc = new URL(res.headers.get('location')!);
    expect(loc.pathname).toBe('/auth/login');
    expect(loc.searchParams.get('redirectTo')).toBe('/admin/dashboard');
  });

  it('STUDENT em /admin/* -> 307 para login (nunca challenge)', async () => {
    mockGetPayload.mockReturnValue({ sub: 'u1', role: 'STUDENT', version: 0 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    expect(new URL(res.headers.get('location')!).pathname).toBe('/auth/login');
  });

  it('ADMIN sem mfaAt -> 307 para challenge com redirectTo', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    const loc = new URL(res.headers.get('location')!);
    expect(loc.pathname).toBe('/auth/mfa/challenge');
    expect(loc.searchParams.get('redirectTo')).toBe('/admin/dashboard');
  });

  it('ADMIN sem mfaAt: redirectTo preserva a query string do destino', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(req('/admin/students?page=3&q=ana'));
    expect(res.status).toBe(307);
    const loc = new URL(res.headers.get('location')!);
    expect(loc.pathname).toBe('/auth/mfa/challenge');
    expect(loc.searchParams.get('redirectTo')).toBe('/admin/students?page=3&q=ana');
  });

  it('ADMIN com mfaAt expirado (> 15 min) -> 307 para challenge', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0, mfaAt: nowSec() - 901 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    expect(new URL(res.headers.get('location')!).pathname).toBe('/auth/mfa/challenge');
  });

  it('ADMIN com mfaAt recente -> passa', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0, mfaAt: nowSec() - 10 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(200);
    expect(res.headers.get('location')).toBeNull();
  });

  it('bypass de dev: ADMIN sem mfaAt passa com NODE_ENV=development + ADMIN_MFA_DEV_BYPASS=true', async () => {
    vi.stubEnv('NODE_ENV', 'development');
    vi.stubEnv('ADMIN_MFA_DEV_BYPASS', 'true');
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(200);
    expect(res.headers.get('location')).toBeNull();
  });

  it('bypass de dev NAO vale fora de development', async () => {
    vi.stubEnv('NODE_ENV', 'production');
    vi.stubEnv('ADMIN_MFA_DEV_BYPASS', 'true');
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    expect(new URL(res.headers.get('location')!).pathname).toBe('/auth/mfa/challenge');
  });

  it('bypass de dev NAO substitui o login: STUDENT continua barrado', async () => {
    vi.stubEnv('NODE_ENV', 'development');
    vi.stubEnv('ADMIN_MFA_DEV_BYPASS', 'true');
    mockGetPayload.mockReturnValue({ sub: 'u1', role: 'STUDENT', version: 0 });
    const res = await proxy(req('/admin/dashboard'));
    expect(res.status).toBe(307);
    expect(new URL(res.headers.get('location')!).pathname).toBe('/auth/login');
  });

  it.each(['/auth/mfa/challenge', '/auth/mfa/setup', '/auth/login'])(
    '%s nunca e gateado (evita loop de redirect)',
    async (path) => {
      mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
      const res = await proxy(req(path));
      expect(res.status).toBe(200);
      expect(res.headers.get('location')).toBeNull();
    },
  );

  it('rotas publicas fora de /admin nao consultam o gate', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(req('/pt-BR'));
    expect(res.status).toBe(200);
  });
});

describe('proxy: allowlist de /api/v1/availability', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('GET sem sessao continua publico e nao recebe headers internos', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/availability?date=2030-06-15', 'GET'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
  });

  it.each([
    ['POST', '/api/v1/availability'],
    ['PATCH', '/api/v1/availability/slot-1/block'],
    ['PATCH', '/api/v1/availability/slot-1/unblock'],
    ['DELETE', '/api/v1/availability/slot-1'],
  ])('%s %s sem sessao -> 401', async (method, path) => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq(path, method));
    expect(res.status).toBe(401);
  });

  it.each([
    ['POST', '/api/v1/availability'],
    ['PATCH', '/api/v1/availability/slot-1/block'],
    ['PATCH', '/api/v1/availability/slot-1/unblock'],
    ['DELETE', '/api/v1/availability/slot-1'],
  ])('%s %s com sessao de admin atravessa com os tres headers', async (method, path) => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(apiReq(path, method));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('a1');
    expect(forwarded(res, 'x-user-role')).toBe('ADMIN');
    expect(forwarded(res, 'x-token-version')).toBe('0');
  });

  it('POST com sessao de aluno atravessa o proxy (o 403 nasce no requireAdmin da rota)', async () => {
    mockGetPayload.mockReturnValue({ sub: 'u1', role: 'STUDENT', version: 0 });
    const res = await proxy(apiReq('/api/v1/availability', 'POST'));
    expect(res.status).not.toBe(401);
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('u1');
    expect(forwarded(res, 'x-user-role')).toBe('STUDENT');
  });
});

describe('proxy: allowlist do pedido de magic-link', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('deslogado alcanca POST /api/v1/auth/magic-link/request sem headers internos', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/auth/magic-link/request', 'POST'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
  });

  it.each([
    '/api/v1/auth/me',
    '/api/v1/auth/logout',
    // O namespace pai NAO entrou na lista: so o caminho completo do pedido e
    // publico, entao rota futura sob /magic-link continua exigindo sessao.
    '/api/v1/auth/magic-link',
    '/api/v1/auth/magic-link/consume',
  ])('vizinha protegida %s sem sessao -> 401', async (path) => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq(path, 'POST'));
    expect(res.status).toBe(401);
  });
});

describe('proxy: allowlist de /api/v1/ebooks/checkout', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('POST anonimo em /api/v1/ebooks/checkout atravessa sem 401 e sem headers internos', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/ebooks/checkout', 'POST'));
    expect(res.status).not.toBe(401);
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
  });

  it.each([
    // O namespace pai NAO entrou na lista: so o caminho completo do checkout e
    // publico, entao /api/v1/ebooks e rotas futuras sob ele exigem sessao.
    '/api/v1/ebooks',
    '/api/v1/ebooks/outra',
  ])('vizinha protegida %s sem sessao -> 401', async (path) => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq(path, 'POST'));
    expect(res.status).toBe(401);
  });

  it('rate limit GENERAL do proxy continua aplicado ao checkout', async () => {
    mockGetPayload.mockReturnValue(null);
    await proxy(apiReq('/api/v1/ebooks/checkout', 'POST'));
    expect(mockCheckRateLimit).toHaveBeenCalledWith(
      expect.stringMatching(/^general:/),
      { maxRequests: 60, windowMs: 60_000 },
    );
  });

  it('GENERAL estourado devolve 429 antes da rota', async () => {
    mockGetPayload.mockReturnValue(null);
    mockCheckRateLimit.mockResolvedValue({ allowed: false, resetAt: Date.now() + 30_000 });
    const res = await proxy(apiReq('/api/v1/ebooks/checkout', 'POST'));
    expect(res.status).toBe(429);
    expect(res.headers.get('Retry-After')).not.toBeNull();
  });
});

describe('proxy: allowlist do callback OAuth do Google Calendar', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('GET anonimo para /api/v1/google/calendar/callback atravessa sem 401 e sem headers internos', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/google/calendar/callback?code=x&state=y', 'GET'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
  });

  it.each([
    // O namespace pai NAO entrou na lista: so o caminho completo do callback e
    // publico, entao connect/revoke e rotas futuras continuam exigindo sessao.
    '/api/v1/google/calendar',
    '/api/v1/google/calendar/connect',
    '/api/v1/google/calendar/revoke',
    '/api/v1/google/calendar/sync',
  ])('vizinha protegida %s sem sessao -> 401', async (path) => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq(path, 'POST'));
    expect(res.status).toBe(401);
  });
});

describe('proxy: aluno autenticado nas mutacoes de disponibilidade (GAP-04)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  // Construtor local: `apiReq` fica intacto; aqui o cliente manda headers proprios.
  function apiReqComHeaders(path: string, method: string, headers: Record<string, string>) {
    return new NextRequest(`http://localhost${path}`, { method, headers });
  }

  // O POST de aluno ja esta coberto no bloco de allowlist acima.
  it.each([
    ['PATCH', '/api/v1/availability/slot-1/block'],
    ['PATCH', '/api/v1/availability/slot-1/unblock'],
    ['DELETE', '/api/v1/availability/slot-1'],
  ])('%s %s com sessao de aluno atravessa com a identidade do JWT (o 403 nasce no requireAdmin)', async (method, path) => {
    mockGetPayload.mockReturnValue({ sub: 's1', role: 'STUDENT', version: 0 });
    const res = await proxy(apiReq(path, method));
    expect(res.status).not.toBe(401);
    expect(res.status).not.toBe(403);
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('s1');
    expect(forwarded(res, 'x-user-role')).toBe('STUDENT');
    expect(forwarded(res, 'x-token-version')).toBe('0');
  });

  it.each([
    ['POST', '/api/v1/availability'],
    ['PATCH', '/api/v1/availability/slot-1/block'],
    ['PATCH', '/api/v1/availability/slot-1/unblock'],
    ['DELETE', '/api/v1/availability/slot-1'],
  ])('%s %s: identidade de admin forjada pelo cliente e trocada pela do JWT do aluno', async (method, path) => {
    mockGetPayload.mockReturnValue({ sub: 's1', role: 'STUDENT', version: 0 });
    const res = await proxy(
      apiReqComHeaders(path, method, { 'x-user-role': 'ADMIN', 'x-user-id': 'a1', 'x-token-version': '9' }),
    );
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('s1');
    expect(forwarded(res, 'x-user-role')).toBe('STUDENT');
    expect(forwarded(res, 'x-token-version')).toBe('0');
  });

  it('GET /api/v1/admin/availability com sessao de aluno -> 403 no proxy (ADMIN_ONLY_PATHS)', async () => {
    mockGetPayload.mockReturnValue({ sub: 's1', role: 'STUDENT', version: 0 });
    const res = await proxy(apiReq('/api/v1/admin/availability?date=2030-06-15', 'GET'));
    expect(res.status).toBe(403);
    expect((await res.json()).error).toBe('Acesso restrito a administradores.');
    expect(forwarded(res, 'x-user-id')).toBeNull();
  });

  it('GET /api/v1/admin/availability com sessao de admin atravessa com os tres headers', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0 });
    const res = await proxy(apiReq('/api/v1/admin/availability?date=2030-06-15', 'GET'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('a1');
    expect(forwarded(res, 'x-user-role')).toBe('ADMIN');
    expect(forwarded(res, 'x-token-version')).toBe('0');
  });
});

describe('proxy: rotas de cron autenticam por CRON_SECRET, nao por sessao', () => {
  const SECRET = 'cron-secret-de-teste';

  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
    vi.stubEnv('CRON_SECRET', SECRET);
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  function cronReq(path: string, headers: Record<string, string> = {}) {
    return new NextRequest(`http://localhost${path}`, { method: 'GET', headers });
  }

  it('bearer correto atravessa sem consultar sessao e o header chega na rota', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(cronReq('/api/v1/cron/jobs', { authorization: `Bearer ${SECRET}` }));
    expect(res.status).toBe(200);
    expect(mockGetPayload).not.toHaveBeenCalled();
    // A rota confere o segredo de novo: o proxy nao pode engolir o header.
    expect(forwarded(res, 'authorization')).toBe(`Bearer ${SECRET}`);
    expect(forwarded(res, 'x-user-id')).toBeNull();
  });

  it('identidade forjada pelo cliente e descartada mesmo com bearer correto', async () => {
    const res = await proxy(
      cronReq('/api/v1/cron/reminders', {
        authorization: `Bearer ${SECRET}`,
        'x-user-id': 'a1',
        'x-user-role': 'ADMIN',
        'x-token-version': '9',
      }),
    );
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
    expect(forwarded(res, 'x-token-version')).toBeNull();
  });

  it.each<[string, Record<string, string>]>([
    ['sem header', {}],
    ['bearer errado', { authorization: 'Bearer outro-segredo' }],
    ['segredo sem o prefixo Bearer', { authorization: SECRET }],
    ['segredo truncado', { authorization: `Bearer ${SECRET.slice(0, -1)}` }],
  ])('%s -> 401 no proxy', async (_label, headers) => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(cronReq('/api/v1/cron/jobs', headers));
    expect(res.status).toBe(401);
  });

  it('sessao de admin nao substitui o segredo', async () => {
    mockGetPayload.mockReturnValue({ sub: 'a1', role: 'ADMIN', version: 0, mfaAt: nowSec() });
    const res = await proxy(cronReq('/api/v1/cron/jobs'));
    expect(res.status).toBe(401);
  });

  it('CRON_SECRET vazio fecha a porta para qualquer header', async () => {
    vi.stubEnv('CRON_SECRET', '');
    const res = await proxy(cronReq('/api/v1/cron/jobs', { authorization: 'Bearer ' }));
    expect(res.status).toBe(401);
  });

  it('prefixo irmao /api/v1/cronjobs nao herda o ramo de cron', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(cronReq('/api/v1/cronjobs', { authorization: `Bearer ${SECRET}` }));
    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Não autorizado. Faça login para continuar.');
  });

  it('rate limit vale antes da checagem do segredo', async () => {
    mockCheckRateLimit.mockResolvedValue({ allowed: false, resetAt: Date.now() + 30_000 });
    const res = await proxy(cronReq('/api/v1/cron/jobs', { authorization: `Bearer ${SECRET}` }));
    expect(res.status).toBe(429);
  });
});

describe('proxy: travessia de cron e webhook (GAP-11)', () => {
  const BEARER = 'Bearer valor-sintetico';
  const ERRADO = 'Bearer valor-sintetico-errado';
  const CANAIS = '/api/v1/cron/google-calendar-channels';
  const RECON = '/api/v1/cron/google-calendar-reconciliation';
  const com = (path: string, method = 'GET', auth = true, bearer = BEARER) =>
    new NextRequest(`http://localhost${path}`, { method, headers: auth ? { authorization: bearer } : {} });
  const atravessa = async (path: string) => {
    const res = await proxy(com(path));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(mockGetPayload).not.toHaveBeenCalled();
    expect(forwarded(res, 'authorization')).toBe(BEARER);
    expect(res.headers.get('x-request-id')).not.toBeNull();
    expect(forwarded(res, 'x-request-id')).toBe(res.headers.get('x-request-id'));
  };
  const barrado = async (req: NextRequest) => {
    const res = await proxy(req);
    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Não autorizado.');
    expect(mockGetPayload).not.toHaveBeenCalled();
  };

  beforeEach(() => {
    vi.clearAllMocks();
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
    mockGetPayload.mockReturnValue(null);
    vi.stubEnv('CRON_SECRET', 'valor-sintetico');
  });

  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it('[REGRESSAO B1] GET de canais com Bearer chega a rota', async () => {
    await atravessa(CANAIS);
  });

  it('[REGRESSAO B2] GET de reconciliacao com Bearer chega a rota', async () => {
    await atravessa(RECON);
  });

  it('[REGRESSAO B3] POST /api/cron com Bearer sai pelo ramo fora de /api/v1', async () => {
    const res = await proxy(com('/api/cron', 'POST'));
    expect(res.status).toBe(200);
    expect(mockGetPayload).not.toHaveBeenCalled();
  });

  it('[REGRESSAO B4] webhook do Google sem auth segue publico', async () => {
    const res = await proxy(com('/api/v1/google/calendar/webhook', 'POST', false));
    expect(res.status).toBe(200);
  });

  it('[CONTROLE B5] segredo valido fora do prefixo de cron nao abre rota de sessao', async () => {
    const res = await proxy(com('/api/v1/google/calendar/sync', 'POST'));
    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Não autorizado. Faça login para continuar.');
  });

  it('[CONTROLE B6] POST de canais com Bearer errado devolve 401', async () => {
    await barrado(com(CANAIS, 'POST', true, ERRADO));
  });

  it('[CONTROLE B7] GET de canais sem auth devolve 401', async () => {
    await barrado(com(CANAIS, 'GET', false));
  });

  it('[CONTROLE B8] GET abaixo de canais com Bearer errado devolve 401', async () => {
    await barrado(com(CANAIS + '/extra', 'GET', true, ERRADO));
  });

  it('[REGRESSAO B9] GET do alias renew com Bearer chega a rota', async () => {
    await atravessa('/api/v1/cron/google-calendar-renew');
  });
});

describe('proxy: /api/v1/webhooks/stripe/ebooks', () => {
  // A Stripe chega sem sessao por construcao: a rota autentica pela assinatura
  // e aplica rate limit proprio (WEBHOOK). O proxy nao muda: o prefixo
  // `/api/v1/webhooks/stripe` ja e publico e `/api/v1/webhooks/` pula o GENERAL.
  beforeEach(() => {
    vi.clearAllMocks();
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
    mockGetPayload.mockReturnValue(null);
  });

  it('POST anonimo atravessa sem 401 e sem headers internos', async () => {
    const res = await proxy(apiReq('/api/v1/webhooks/stripe/ebooks', 'POST'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
  });

  it('rate limit GENERAL do proxy nao e aplicado ao webhook', async () => {
    await proxy(apiReq('/api/v1/webhooks/stripe/ebooks', 'POST'));
    expect(mockCheckRateLimit).not.toHaveBeenCalled();
  });

  it('/api/v1/ebooks sem sessao continua 401', async () => {
    const res = await proxy(apiReq('/api/v1/ebooks', 'POST'));
    expect(res.status).toBe(401);
  });
});

describe('proxy: pagina de venda de ebook com slug fora do catalogo', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  const rewriteOf = (res: Response) => res.headers.get('x-middleware-rewrite');

  it.each([
    '/ebooks/slug-inexistente-404',
    '/ebooks/slug-inexistente-404/',
    // Reservado: nunca esta no registro, entao tambem sai 404.
    '/ebooks/acesso',
  ])('%s reescreve para caminho sem rota (404 real antes do stream)', async (path) => {
    const res = await proxy(req(path));
    expect(new URL(rewriteOf(res) ?? '').pathname).toBe('/_ebook-nao-encontrado');
    // O not-found continua recebendo o locale da landing e os headers de seguranca.
    expect(forwarded(res, 'x-landing-locale')).not.toBeNull();
    expect(res.headers.get('X-Frame-Options')).toBe('DENY');
  });

  it.each([
    '/ebooks',
    // Registrado no catalogo pelo item 014 do loop de ebooks.
    '/ebooks/brazilian-portuguese-for-english-speakers',
    '/ebooks/portugues-brasileno-para-hispanohablantes',
    '/ebooks/portoghese-brasiliano-per-italofoni',
    '/ebooks/portoghese-brasiliano-per-italofoni/sucesso',
    '/ebooks/acesso/token-qualquer',
  ])('%s segue sem reescrita', async (path) => {
    const res = await proxy(req(path));
    expect(rewriteOf(res)).toBeNull();
    expect(res.headers.get('x-middleware-next')).toBe('1');
  });
});

describe('proxy: CSP com nonce por requisicao nas paginas', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  const nonceOf = (csp: string | null) => /'nonce-([^']+)'/.exec(csp ?? '')?.[1];

  it('pagina recebe script-src com self e nonce, sem unsafe-inline nem strict-dynamic', async () => {
    const res = await proxy(req('/ebooks'));
    const csp = res.headers.get('Content-Security-Policy');
    expect(csp).toMatch(/script-src 'self' 'nonce-[A-Za-z0-9+/=]+' https:\/\/challenges\.cloudflare\.com/);
    expect(csp).not.toMatch(/script-src[^;]*'unsafe-inline'/);
    // strict-dynamic faria o navegador ignorar 'self' e bloquear o
    // email-decode.min.js que a Cloudflare injeta sem nonce.
    expect(csp).not.toMatch(/script-src[^;]*'strict-dynamic'/);
    expect(csp).toContain("frame-ancestors 'none'");
  });

  it('repassa o mesmo nonce na requisicao (x-nonce e content-security-policy)', async () => {
    const res = await proxy(req('/'));
    const nonce = nonceOf(res.headers.get('Content-Security-Policy'));
    expect(nonce).toBeTruthy();
    expect(forwarded(res, 'x-nonce')).toBe(nonce);
    expect(nonceOf(forwarded(res, 'content-security-policy'))).toBe(nonce);
  });

  it('gera nonce novo a cada requisicao', async () => {
    const a = nonceOf((await proxy(req('/'))).headers.get('Content-Security-Policy'));
    const b = nonceOf((await proxy(req('/'))).headers.get('Content-Security-Policy'));
    expect(a).not.toBe(b);
  });
});

describe('proxy: cadastro alinhado ao proxy (F02.4)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.spyOn(console, 'warn').mockImplementation(() => {});
    mockCheckRateLimit.mockResolvedValue({ allowed: true, resetAt: Date.now() + 1000 });
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.restoreAllMocks();
  });

  it('o caminho que o formulario usa (API.AUTH.REGISTER) e publico no proxy', async () => {
    // Caso divergente de F02.4: o formulario postava em /api/v1/auth, que o proxy
    // trata como rota autenticada; o anonimo recebia 401 antes do handler.
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq(API.AUTH.REGISTER, 'POST'));
    expect(res.status).not.toBe(401);
    expect(mockCheckRateLimit).toHaveBeenCalledWith(
      expect.stringMatching(/^register:/),
      expect.anything(),
    );
  });

  it('POST anonimo em /api/v1/auth/register atravessa sem headers internos e com AUTH_REGISTER', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/auth/register', 'POST'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBeNull();
    expect(forwarded(res, 'x-user-role')).toBeNull();
    expect(forwarded(res, 'x-token-version')).toBeNull();
    expect(mockCheckRateLimit).toHaveBeenCalledTimes(1);
    expect(mockCheckRateLimit.mock.calls[0]?.[0]).toMatch(/^register:/);
  });

  it('a rota de cadastro mora no caminho que o proxy libera, e a raiz /api/v1/auth nao tem handler', () => {
    const authDir = path.join(process.cwd(), 'src/app/api/v1/auth');
    expect(fs.existsSync(path.join(authDir, 'register/route.ts'))).toBe(true);
    expect(fs.existsSync(path.join(authDir, 'route.ts'))).toBe(false);
  });

  it('POST anonimo na raiz /api/v1/auth falha fechado com 401', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/auth', 'POST'));
    expect(res.status).toBe(401);
  });

  it('com sessao, a raiz /api/v1/auth e rota autenticada comum (sem AUTH_REGISTER)', async () => {
    mockGetPayload.mockReturnValue({ sub: 'u1', role: 'STUDENT', version: 0 });
    const res = await proxy(apiReq('/api/v1/auth', 'POST'));
    expect(res.status).toBe(200);
    expect(forwarded(res, 'x-user-id')).toBe('u1');
    expect(mockCheckRateLimit.mock.calls[0]?.[0]).toMatch(/^general:/);
  });

  it('GET anonimo em /api/v1/auth/me segue 401 (namespace nao foi aberto)', async () => {
    mockGetPayload.mockReturnValue(null);
    const res = await proxy(apiReq('/api/v1/auth/me'));
    expect(res.status).toBe(401);
  });
});
