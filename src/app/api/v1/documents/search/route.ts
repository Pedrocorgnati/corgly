import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/prisma';
import { apiResponse } from '@/lib/auth';
import { requireAuth } from '@/lib/auth-guard';
import { checkRateLimit, RATE_LIMITS } from '@/lib/rate-limit';

/**
 * Falha desta rota: codigo de erro ESTAVEL, sem copy.
 *
 * A busca e consumida pelo `DocumentSearch`, montado na tela de historico do
 * aluno, e o aluno le em pt-BR, en-US, es-ES ou it-IT. Como a mensagem autoral
 * do servidor vence o catalogo no `api-client` (`body.error ?? catalogo`),
 * qualquer texto cravado aqui seria entregue igual aos quatro publicos. Por isso
 * `error` fica nulo de proposito: quem resolve a copy e `src/lib/errors/copy.ts`,
 * no locale ativo, a partir do `code`.
 *
 * Os codigos sao os mesmos que o `api-client` sintetiza (`AUTH_001`,
 * `RATE_LIMITED`, `INTERNAL_ERROR`), entao consumidor que ramifica por
 * `err.code` continua enxergando o valor esperado.
 */
function errorResponse(code: string, status: number, headers?: HeadersInit) {
  return NextResponse.json({ ...apiResponse(null), code }, { status, headers });
}

/**
 * GET /api/v1/documents/search?q=<term>&page=<n>&limit=<n>
 *
 * Busca por ocorrencias do termo no plainTextSnapshot de SessionDocuments
 * acessiveis pelo usuario logado.
 *
 * Escopo:
 *   - STUDENT → apenas docs de sessoes onde studentId === userId
 *   - ADMIN   → todos os docs
 *
 * Retorna itens com snippet contendo o termo destacado (marcadores <mark>).
 */
export async function GET(request: NextRequest) {
  // Sessao ausente OU emitida antes de troca de senha/revogacao (tokenVersion
  // divergente): mesmo AUTH_001 sem copy, o contrato de erro desta rota.
  const auth = await requireAuth(request);
  if (auth instanceof NextResponse) {
    return errorResponse('AUTH_001', 401);
  }
  const userId = auth.id;
  const role = auth.role;

  const rl = await checkRateLimit(`docs-search:${userId}`, RATE_LIMITS.SESSIONS_CREATE);
  if (!rl.allowed) {
    // `Retry-After` em segundos: diz QUANTO esperar sem depender de idioma
    // nenhum, e substitui o "Aguarde 1 minuto." que estava cravado em pt-BR.
    const retryAfter = Math.max(1, Math.ceil((rl.resetAt - Date.now()) / 1000));
    return errorResponse('RATE_LIMITED', 429, { 'Retry-After': String(retryAfter) });
  }

  const { searchParams } = request.nextUrl;
  const rawQ = (searchParams.get('q') ?? '').trim();
  const page = Math.max(1, Number(searchParams.get('page') ?? '1'));
  const limit = Math.min(50, Math.max(1, Number(searchParams.get('limit') ?? '20')));

  if (rawQ.length < 2) {
    return NextResponse.json(
      apiResponse({ data: [], total: 0, page, limit, totalPages: 0 }),
    );
  }

  // Sanitiza o termo (evita wildcards/injection no LIKE)
  const q = rawQ.replace(/[%_\\]/g, (c) => `\\${c}`);
  const like = `%${q}%`;

  try {
    const where = {
      plainTextSnapshot: { contains: q },
      ...(role === 'ADMIN'
        ? {}
        : { session: { studentId: userId } }),
    } as const;

    const [total, docs] = await prisma.$transaction([
      prisma.sessionDocument.count({ where }),
      prisma.sessionDocument.findMany({
        where,
        orderBy: { updatedAt: 'desc' },
        skip: (page - 1) * limit,
        take: limit,
        select: {
          id: true,
          sessionId: true,
          updatedAt: true,
          plainTextSnapshot: true,
          session: {
            select: {
              id: true,
              startAt: true,
              status: true,
              studentId: true,
              student: { select: { id: true, name: true } },
            },
          },
        },
      }),
    ]);

    const data = docs.map((d) => {
      const text = d.plainTextSnapshot ?? '';
      const lower = text.toLowerCase();
      const idx = lower.indexOf(q.toLowerCase());
      const start = Math.max(0, idx - 60);
      const end = Math.min(text.length, idx + q.length + 60);
      const raw = text.slice(start, end);
      // Highlight inline via marcador <mark> — consumidor e responsavel por renderizar.
      const escaped = raw
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
      const re = new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'ig');
      const snippet = (start > 0 ? '…' : '') + escaped.replace(re, (m) => `<mark>${m}</mark>`) + (end < text.length ? '…' : '');

      return {
        id: d.id,
        sessionId: d.sessionId,
        updatedAt: d.updatedAt.toISOString(),
        session: {
          id: d.session.id,
          startAt: d.session.startAt.toISOString(),
          status: d.session.status,
          studentName: d.session.student?.name ?? null,
        },
        snippet,
      };
    });

    return NextResponse.json(
      apiResponse({
        data,
        total,
        page,
        limit,
        totalPages: Math.ceil(total / limit),
      }),
    );
  } catch {
    // `like` nao utilizado porque Prisma `contains` ja cuida do LIKE seguro;
    // mantemos a sanitizacao acima caso uma futura migracao passe para $queryRaw.
    void like;
    return errorResponse('INTERNAL_ERROR', 500);
  }
}
