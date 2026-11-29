import { NextRequest, NextResponse } from 'next/server';
import { getPayloadFromRequest, apiResponse } from '@/lib/auth';
import { isMfaRecent } from '@/lib/auth/mfa-recency';
import { isAdminMfaBypassed } from '@/lib/auth/mfa-bypass';
import { checkRateLimit, RATE_LIMITS, type RateLimitConfig } from '@/lib/rate-limit';
import { UserRole } from '@/lib/constants/enums';
import { resolveLandingLocaleFromRequest } from '@/lib/landing-locale-server';
import { buildContentSecurityPolicy, generateNonce, NONCE_HEADER } from '@/lib/security/csp';

import { ebookRegistry } from '../content/ebooks/index';

const PUBLIC_API_PATHS = [
  // Cadastro anonimo: quem se cadastra chega sem sessao por construcao. A rota
  // mora em `api/v1/auth/register` (F02.4: antes o formulario postava na raiz
  // `/api/v1/auth`, que caia no ramo autenticado e devolvia 401). Caminho
  // COMPLETO de proposito: listar `/api/v1/auth` abriria todo `/api/v1/auth/*`
  // (me, delete-account, export-data, mfa). A rota repete o rate limit
  // AUTH_REGISTER na mesma chave `register:{ip}`, como o login.
  '/api/v1/auth/register',
  '/api/v1/auth/login',
  '/api/v1/auth/confirm-email',
  '/api/v1/auth/forgot-password',
  '/api/v1/auth/reset-password',
  '/api/v1/auth/resend-confirmation',
  // Pedido de magic-link: quem pede login sem senha e, por definicao, quem nao
  // tem sessao. Fora desta lista o proxy respondia 401 antes de a rota rodar e
  // o login sem senha ficava inacessivel. Entrada com o caminho COMPLETO de
  // proposito: `matchesPrefix` casa `p` e tudo sob `p + '/'`, entao listar
  // `/api/v1/auth/magic-link` abriria o namespace inteiro para qualquer rota
  // futura. O CONSUMO do token nao passa por aqui — mora na pagina
  // `(public)/auth/magic-link/callback`, que nao e rota de API.
  '/api/v1/auth/magic-link/request',
  // Callback OAuth do Google Calendar: GET de redirect do navegador do
  // professor voltando do consentimento, chega sem sessao por construcao. Sem
  // esta entrada o proxy responderia 401 antes do handler (mesma classe de
  // defeito que o magic-link acima e que o item 002 corrigiu para
  // availability). Caminho COMPLETO de proposito: `matchesPrefix` casa `p` e
  // tudo sob `p + '/'`, entao listar o prefixo abriria o namespace inteiro.
  // Vai em PUBLIC_API_PATHS e nao em PUBLIC_API_READ_ONLY_PATHS porque o
  // callback muda estado (upsert da credencial) apesar de ser GET.
  '/api/v1/google/calendar/callback',
  // Webhook de push notifications do Google Calendar: POST de Google para
  // notificar mudancas na agenda. Chega sem sessao por construcao; autenticacao
  // por channelId + channelToken. Caminho COMPLETO de proposito.
  '/api/v1/google/calendar/webhook',
  '/api/v1/auth/cancel-deletion',
  '/api/v1/auth/cookie-consent', // Unauthenticated visitors must be able to set cookie consent (LGPD)
  '/api/v1/webhooks/stripe',
  '/api/v1/content',
  '/api/v1/email/unsubscribe',
  '/api/v1/privacy/data-requests', // DSR público: titular anônimo abre pedido sem sessão (LGPD Art. 18)
  // Checkout de ebook: compra anonima, sem conta, por construcao. A rota aplica
  // rate limit proprio (EBOOK_CHECKOUT) e confere Origin. Caminho COMPLETO de
  // proposito: `/api/v1/ebooks` e as demais rotas sob ele continuam exigindo
  // sessao.
  '/api/v1/ebooks/checkout',
];

// Rotas de API cujo GET e publico (aluno anonimo consulta horario) mas cujas
// mutacoes exigem sessao: POST, PATCH e DELETE seguem para o ramo autenticado,
// que injeta x-user-id, x-user-role e x-token-version lidos pelo requireAdmin.
// Deliberadamente fora de ADMIN_ONLY_PATHS: o 403 de aluno deve nascer do
// requireAdmin da rota, nao do proxy.
const PUBLIC_API_READ_ONLY_PATHS = [
  '/api/v1/availability',
];

const ADMIN_ONLY_PATHS = [
  '/api/v1/admin',
  '/api/v1/credits/manual',
];

// Rotas de cron (crontab do servidor, scheduler da Vercel) chegam sem sessao por
// construcao: autenticam por `Authorization: Bearer ${CRON_SECRET}`. Sem ramo
// proprio o proxy respondia o 401 de sessao antes de a rota rodar e nenhum cron
// executava em producao. Fora de PUBLIC_API_PATHS de proposito: o proxy confere o
// segredo aqui e a rota confere de novo, entao o namespace nunca fica aberto para
// quem nao tem o segredo, nem para rota futura que esqueca a propria checagem.
const CRON_API_PREFIX = '/api/v1/cron';

// Rotas de UI admin que exigem MFA recente (redirect 307 para challenge se ausente).
// Assets estaticos, login e a propria challenge nao entram nesta lista (evita loop).
const ADMIN_UI_MFA_REQUIRED = '/admin';
const MFA_CHALLENGE_PATH = '/auth/mfa/challenge';
const MFA_ALLOWLIST_PREFIXES = [
  '/_next',
  '/auth/login',
  '/auth/mfa',
  '/maintenance',
  '/api/',
];

// Pagina de venda de ebook: `/ebooks/{slug}`. Slug fora do catalogo precisa de
// 404 de verdade, e a pagina sozinha nao consegue: o `loading.tsx` da raiz
// comeca o streaming com 200 antes do `notFound()` (soft-404). O proxy decide
// antes do stream e reescreve para um caminho sem rota, que o Next responde com
// o not-found da raiz e status 404. O catalogo e fixo no build, entao o Set e
// montado uma vez. Slug reservado (`acesso`) nunca esta no registro.
const EBOOK_SALE_PATH = /^\/ebooks\/([^/]+)\/?$/;
const EBOOK_SALE_SLUGS: ReadonlySet<string> = new Set(ebookRegistry.map((entry) => entry.slug));
// Pasta com `_` e privada no App Router: nunca vira rota.
const EBOOK_NOT_FOUND_PATH = '/_ebook-nao-encontrado';

function isUnknownEbookSalePath(pathname: string): boolean {
  const match = EBOOK_SALE_PATH.exec(pathname);
  return match !== null && !EBOOK_SALE_SLUGS.has(match[1]);
}

function getClientIp(request: NextRequest): string {
  return (
    request.headers.get('x-forwarded-for')?.split(',')[0].trim() ??
    request.headers.get('x-real-ip') ??
    'unknown'
  );
}

function addSecurityHeaders(response: NextResponse, correlationId?: string): NextResponse {
  response.headers.set('X-Frame-Options', 'DENY');
  response.headers.set('X-Content-Type-Options', 'nosniff');
  response.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');
  response.headers.set('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  response.headers.set('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
  if (correlationId) response.headers.set('x-request-id', correlationId);
  return response;
}

// Internal trust headers that must never be accepted from clients.
// These are set exclusively by the proxy after JWT verification.
const INTERNAL_HEADERS = ['x-user-id', 'x-user-role', 'x-token-version'];

function stripInternalHeaders(request: NextRequest): NextRequest {
  const mutable = new Headers(request.headers);
  for (const header of INTERNAL_HEADERS) {
    mutable.delete(header);
  }
  // Return a new NextRequest-compatible object with stripped headers.
  // We cannot mutate NextRequest directly; instead we pass the stripped
  // headers to NextResponse.next() at each return site via a shared helper.
  // Store stripped headers on the request object for use below.
  (request as NextRequest & { _strippedHeaders?: Headers })._strippedHeaders = mutable;
  return request;
}

function nextWithStripped(
  request: NextRequest & { _strippedHeaders?: Headers },
  extraHeaders?: Record<string, string>,
  rewriteTo?: URL,
): NextResponse {
  const base = request._strippedHeaders ?? new Headers(request.headers);
  // Copia entrada a entrada, nao por `new Headers(base)`: sob o vitest, copiar de
  // novo um Headers derivado de NextRequest perde as entradas da primeira copia
  // (Node 22/24 puro nao reproduz). Com o forEach os testes enxergam o mesmo
  // repasse de headers que a producao.
  const merged = new Headers();
  base.forEach((value, key) => merged.append(key, value));
  if (extraHeaders) {
    for (const [k, v] of Object.entries(extraHeaders)) {
      merged.set(k, v);
    }
  }
  return rewriteTo
    ? NextResponse.rewrite(rewriteTo, { request: { headers: merged } })
    : NextResponse.next({ request: { headers: merged } });
}

/**
 * Prefixos de area logada. Espelha os segmentos de rota de `src/app/(student)/`,
 * `src/app/(admin)/` e `src/app/(minimal)/session`; tudo que nao casa aqui e
 * tratado como pagina publica da landing.
 *
 * REGRA: segmento novo em `(student)/` ou `(admin)/` entra NESTA lista no mesmo
 * commit. Rota logada ausente daqui nao ganha acesso indevido (quem autoriza e o
 * bloco de sessao acima), mas passa a receber o header de locale da landing, ou
 * seja, o proxy passa a trata-la como pagina de marketing.
 */
const PRIVATE_PATH_PREFIXES = [
  // (student)
  '/account',
  '/billing',
  '/credits',
  '/dashboard',
  '/exercises',
  '/history',
  '/library',
  '/onboarding',
  '/progress',
  '/schedule',
  '/support',
  // (student) e (minimal)
  '/session',
  // (admin)
  '/admin',
  '/analytics',
];

function isPublicLandingPath(pathname: string): boolean {
  if (pathname.startsWith('/api')) return false;
  if (pathname.startsWith('/_next')) return false;
  return !PRIVATE_PATH_PREFIXES.some((p) => pathname === p || pathname.startsWith(`${p}/`));
}

function generateCorrelationId(): string {
  // crypto.randomUUID disponivel via Web Crypto (proxy roda no runtime Node.js no Next 16)
  try {
    return crypto.randomUUID();
  } catch {
    return `req-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 10)}`;
  }
}

// Comparacao em tempo constante: `===` retorna no primeiro caractere divergente e
// deixa o tempo de resposta revelar quanto do segredo o chamador ja acertou.
function hasValidCronSecret(request: NextRequest): boolean {
  const secret = process.env.CRON_SECRET;
  if (!secret) return false;
  const header = request.headers.get('authorization') ?? '';
  const expected = `Bearer ${secret}`;
  if (header.length !== expected.length) return false;
  let diff = 0;
  for (let i = 0; i < expected.length; i++) {
    diff |= header.charCodeAt(i) ^ expected.charCodeAt(i);
  }
  return diff === 0;
}

export async function proxy(request: NextRequest) {
  const { pathname, search } = request.nextUrl;

  // Strip internal trust headers from ALL incoming requests.
  // Prevents clients from forging x-user-id/x-user-role/x-token-version.
  stripInternalHeaders(request);

  // CorrelationId: aceitar x-request-id inbound (mesh/proxy) ou gerar novo.
  const correlationId = request.headers.get('x-request-id') ?? generateCorrelationId();
  (request as NextRequest & { _strippedHeaders?: Headers })._strippedHeaders?.set('x-request-id', correlationId);

  // ─── Maintenance mode ─────────────────────────────────────────────────────
  if (
    process.env.MAINTENANCE_MODE === 'true' &&
    !pathname.startsWith('/api/v1/health') &&
    !pathname.startsWith('/maintenance') &&
    !pathname.startsWith('/_next')
  ) {
    if (pathname.startsWith('/api/')) {
      const res = NextResponse.json(
        { error: 'Service temporarily unavailable', code: 'SYS_002' },
        { status: 503 },
      );
      return addSecurityHeaders(res, correlationId);
    }
    return NextResponse.redirect(new URL('/maintenance', request.url));
  }

  // ─── Non-API routes ────────────────────────────────────────────────────────
  if (!pathname.startsWith('/api/v1')) {
    // Gate de MFA para rotas admin UI (ex: /admin/*).
    // Allowlist: assets, login, a propria challenge e qualquer /api/ (tratada abaixo).
    const isAdminUi = pathname.startsWith(ADMIN_UI_MFA_REQUIRED);
    const isAllowlisted = MFA_ALLOWLIST_PREFIXES.some((p) => pathname.startsWith(p));

    if (isAdminUi && !isAllowlisted) {
      const adminPayload = getPayloadFromRequest(request);

      // Sem sessao ou sem role admin: redirect para login (nao para challenge)
      if (!adminPayload || adminPayload.role !== UserRole.ADMIN) {
        const loginUrl = new URL('/auth/login', request.url);
        loginUrl.searchParams.set('redirectTo', pathname);
        return NextResponse.redirect(loginUrl, { status: 307 });
      }

      // Admin autenticado mas MFA ausente ou expirado: redirect para challenge.
      // Em desenvolvimento com ADMIN_MFA_DEV_BYPASS=true (.env.development.local)
      // apenas ESTE redirect e pulado; o redirect para login acima continua valendo.
      if (!isAdminMfaBypassed() && !isMfaRecent(adminPayload.mfaAt)) {
        // pathname + search: a query (paginacao, filtros) sobrevive ao challenge;
        // a pagina de challenge sanitiza o valor (sanitizeAdminRedirectTo).
        const challengeUrl = new URL(MFA_CHALLENGE_PATH, request.url);
        challengeUrl.searchParams.set('redirectTo', pathname + search);
        const res = NextResponse.redirect(challengeUrl, { status: 307 });
        return addSecurityHeaders(res, correlationId);
      }
    }

    // CSP com nonce por requisicao (ver src/lib/security/csp.ts). O header vai na
    // requisicao, de onde o Next le o nonce para os proprios scripts inline, e na
    // resposta, que e o que o navegador aplica.
    const nonce = generateNonce();
    const csp = buildContentSecurityPolicy(nonce, process.env.NODE_ENV === 'development');
    const extraHeaders: Record<string, string> = {
      'x-request-id': correlationId,
      [NONCE_HEADER]: nonce,
      'content-security-policy': csp,
    };
    if (isPublicLandingPath(pathname)) {
      extraHeaders['x-landing-locale'] = resolveLandingLocaleFromRequest(request);
    }
    const rewriteTo = isUnknownEbookSalePath(pathname)
      ? new URL(EBOOK_NOT_FOUND_PATH, request.url)
      : undefined;
    const res = addSecurityHeaders(
      nextWithStripped(request, extraHeaders, rewriteTo),
      correlationId,
    );
    res.headers.set('Content-Security-Policy', csp);
    // A URL de acesso ao ebook carrega o token: nenhum Referer pode vaza-lo.
    if (pathname.startsWith('/ebooks/acesso/')) {
      res.headers.set('Referrer-Policy', 'no-referrer');
    }
    return res;
  }

  // ─── Rate limiting (skip webhooks Stripe) ─────────────────────────────────
  if (!pathname.startsWith('/api/v1/webhooks/')) {
    const ip = getClientIp(request);
    let limitConfig: RateLimitConfig = RATE_LIMITS.GENERAL;
    let limitKey = `general:${ip}`;

    if (pathname === '/api/v1/auth/login') {
      limitConfig = RATE_LIMITS.AUTH_LOGIN;
      limitKey = `login:${ip}`;
    } else if (pathname === '/api/v1/auth/forgot-password') {
      limitConfig = RATE_LIMITS.AUTH_FORGOT;
      limitKey = `forgot:${ip}`;
    } else if (pathname === '/api/v1/auth/register') {
      limitConfig = RATE_LIMITS.AUTH_REGISTER;
      limitKey = `register:${ip}`;
    } else if (pathname === '/api/v1/auth/resend-confirmation') {
      limitConfig = RATE_LIMITS.AUTH_RESEND;
      limitKey = `resend-confirm:${ip}`;
    }

    const result = await checkRateLimit(limitKey, limitConfig);
    if (!result.allowed) {
      const retryAfter = Math.ceil((result.resetAt - Date.now()) / 1000);
      const res = NextResponse.json(
        { error: 'Too many requests', code: 'RATE_001' },
        {
          status: 429,
          headers: {
            'Retry-After': String(retryAfter),
            'X-RateLimit-Limit': String(limitConfig.maxRequests),
            'X-RateLimit-Remaining': '0',
            'X-RateLimit-Reset': String(result.resetAt),
          },
        },
      );
      return addSecurityHeaders(res, correlationId);
    }
  }

  // ─── Cron: segredo compartilhado no lugar da sessao ───────────────────────
  // Depois do rate limit de proposito: tentativa de adivinhar o segredo consome
  // a mesma cota por IP que qualquer outra chamada.
  if (pathname === CRON_API_PREFIX || pathname.startsWith(`${CRON_API_PREFIX}/`)) {
    if (!hasValidCronSecret(request)) {
      const res = NextResponse.json(apiResponse(null, 'Não autorizado.'), { status: 401 });
      return addSecurityHeaders(res, correlationId);
    }
    return addSecurityHeaders(
      nextWithStripped(request, { 'x-request-id': correlationId }),
      correlationId,
    );
  }

  // ─── Allow public API paths without auth ──────────────────────────────────
  const matchesPrefix = (list: string[]) =>
    list.some((p) => pathname === p || pathname.startsWith(p + '/'));

  const isPublic =
    matchesPrefix(PUBLIC_API_PATHS) ||
    (request.method === 'GET' && matchesPrefix(PUBLIC_API_READ_ONLY_PATHS));
  if (isPublic) {
    return addSecurityHeaders(
      nextWithStripped(request, { 'x-request-id': correlationId }),
      correlationId,
    );
  }

  // ─── Verify JWT ───────────────────────────────────────────────────────────
  const payload = getPayloadFromRequest(request);
  if (!payload) {
    const res = NextResponse.json(
      apiResponse(null, 'Não autorizado. Faça login para continuar.'),
      { status: 401 },
    );
    return addSecurityHeaders(res, correlationId);
  }

  // ─── Admin-only paths ─────────────────────────────────────────────────────
  const isAdminOnly = ADMIN_ONLY_PATHS.some(
    (p) => pathname === p || pathname.startsWith(p + '/'),
  );
  if (isAdminOnly && payload.role !== UserRole.ADMIN) {
    const res = NextResponse.json(
      apiResponse(null, 'Acesso restrito a administradores.'),
      { status: 403 },
    );
    return addSecurityHeaders(res, correlationId);
  }

  // ─── Forward user context to route handlers via headers ───────────────────
  // nextWithStripped already removed any client-supplied internal headers;
  // we now set them from the verified JWT payload only.
  return addSecurityHeaders(
    nextWithStripped(request, {
      'x-request-id': correlationId,
      'x-user-id': payload.sub,
      'x-user-role': payload.role,
      'x-token-version': String(payload.version),
    }),
    correlationId,
  );
}

export const config = {
  matcher: [
    // Apply to all routes except static assets
    '/((?!_next/static|_next/image|favicon.ico|.*\\.(?:svg|png|jpg|jpeg|gif|webp)$).*)',
  ],
};
