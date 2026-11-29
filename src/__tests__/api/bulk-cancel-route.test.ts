// @vitest-environment node
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { NextRequest } from 'next/server';

const mockFindUnique = vi.hoisted(() => vi.fn());

// requireAdmin confere a versao do token no banco (F02.1).
vi.mock('@/lib/prisma', () => ({ prisma: { user: { findUnique: mockFindUnique } } }));

vi.mock('@/lib/auth', () => ({
  apiResponse: (data: unknown, error?: string | null, message?: string | null) => ({
    data,
    error: error ?? null,
    message: message ?? null,
  }),
}));
vi.mock('@/services/session.service', () => ({
  sessionService: { bulkCancelPreview: vi.fn(), bulkCancel: vi.fn() },
}));

import { sessionService } from '@/services/session.service';
import { GET, POST } from '@/app/api/v1/sessions/bulk-cancel/route';

const mockPreview = vi.mocked(sessionService.bulkCancelPreview);
const mockBulkCancel = vi.mocked(sessionService.bulkCancel);

/** Usuarios do banco simulado: sessao vigente na tokenVersion 0. */
const USUARIOS: Record<string, { id: string; role: string; tokenVersion: number }> = {
  'admin-1': { id: 'admin-1', role: 'ADMIN', tokenVersion: 0 },
  'student-1': { id: 'student-1', role: 'STUDENT', tokenVersion: 0 },
};

/**
 * Headers que o proxy injeta para o papel pedido (identidade coerente com o
 * banco simulado); `null` = pedido sem identidade.
 */
function identidade(role: string | null, tokenVersion = '0'): Record<string, string> {
  if (!role) return {};
  const userId = role === 'ADMIN' ? 'admin-1' : 'student-1';
  return { 'x-user-id': userId, 'x-user-role': role, 'x-token-version': tokenVersion };
}

function pedido(query: string, role: string | null = 'ADMIN', tokenVersion = '0'): NextRequest {
  return new NextRequest(`http://localhost/api/v1/sessions/bulk-cancel${query}`, {
    headers: identidade(role, tokenVersion),
  });
}

function pedidoPost(body: unknown, role: string | null = 'ADMIN', tokenVersion = '0'): NextRequest {
  const headers: Record<string, string> = { 'content-type': 'application/json', ...identidade(role, tokenVersion) };
  return new NextRequest('http://localhost/api/v1/sessions/bulk-cancel', {
    method: 'POST',
    body: JSON.stringify(body),
    headers,
  });
}

// GAP-09: os casos travam o guard, a validacao da previa e a serializacao do
// resultado do POST sem campo acrescentado. F02.1: o guard passou a ser o
// requireAdmin (versao do token conferida no banco).
describe('GET e POST /api/v1/sessions/bulk-cancel (GAP-09)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockFindUnique.mockImplementation(async ({ where }: { where: { id: string } }) => USUARIOS[where.id] ?? null);
  });

  it('[REGRESSAO e1] deve recusar a previa com 403 para aluno e 401 para pedido sem papel', async () => {
    const aluno = await GET(pedido('?startDate=2026-04-01&endDate=2026-04-30', 'STUDENT'));
    expect(aluno.status).toBe(403);
    expect((await aluno.json()).error).toBe('Acesso restrito a administradores.');

    // F02.1: sem identidade o requireAuth responde 401 (antes 403). Em producao o
    // proxy ja respondia 401 a pedido sem JWT neste prefixo nao publico.
    const semPapel = await GET(pedido('?startDate=2026-04-01&endDate=2026-04-30', null));
    expect(semPapel.status).toBe(401);
    expect((await semPapel.json()).error).toBe('Não autorizado.');

    expect(mockPreview).not.toHaveBeenCalled();
  });

  it('[REGRESSAO e2] deve devolver 400 quando a previa chega sem endDate', async () => {
    const res = await GET(pedido('?startDate=2026-04-01'));

    expect(res.status).toBe(400);
    const corpo = await res.json();
    expect(corpo.error).toBe('Dados inválidos.');
    expect(corpo.message).toBe('startDate e endDate são obrigatórios.');
    expect(mockPreview).not.toHaveBeenCalled();
  });

  it('[REGRESSAO e3] deve devolver 400 quando endDate vem antes de startDate na previa', async () => {
    const res = await GET(pedido('?startDate=2026-04-30&endDate=2026-04-01'));

    expect(res.status).toBe(400);
    expect((await res.json()).message).toBe('endDate deve ser maior ou igual a startDate.');
    expect(mockPreview).not.toHaveBeenCalled();
  });

  it('[REGRESSAO e4] deve devolver a previa do servico com 200 para admin', async () => {
    mockPreview.mockResolvedValue({ sessionsToCancel: 7, slotsToBlock: 12 });

    const res = await GET(pedido('?startDate=2026-04-01&endDate=2026-04-30'));

    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({ data: { sessionsToCancel: 7, slotsToBlock: 12 }, error: null, message: null });
    expect(mockPreview).toHaveBeenCalledTimes(1);
    expect(mockPreview).toHaveBeenCalledWith({ startDate: '2026-04-01', endDate: '2026-04-30' });
  });

  it('[REGRESSAO e5] deve recusar o POST com 403 para quem nao e admin', async () => {
    const res = await POST(pedidoPost({ startDate: '2026-04-01', endDate: '2026-04-30', reason: 'Ferias' }, 'STUDENT'));

    expect(res.status).toBe(403);
    expect((await res.json()).error).toBe('Acesso restrito a administradores.');
    expect(mockBulkCancel).not.toHaveBeenCalled();
  });

  it('[REGRESSAO e6] deve serializar o resultado do servico sem acrescentar nem remover campo', async () => {
    const resultado = { cancelled: 1, refunded: 1, blocked: 4, errors: [{ sessionId: 'sess-x', code: 'SESSION_080' }] };
    mockBulkCancel.mockResolvedValue(resultado);

    const res = await POST(pedidoPost({ startDate: '2026-04-01', endDate: '2026-04-30', reason: 'Ferias' }));

    expect(res.status).toBe(200);
    expect(await res.text()).toBe(JSON.stringify({ data: resultado, error: null, message: 'Aulas canceladas em lote.' }));
    expect(mockBulkCancel).toHaveBeenCalledTimes(1);
  });

  it('[F02.1] deve recusar a previa com 401 quando a sessao admin foi emitida antes da revogacao', async () => {
    mockFindUnique.mockResolvedValue({ id: 'admin-1', role: 'ADMIN', tokenVersion: 1 });

    const res = await GET(pedido('?startDate=2026-04-01&endDate=2026-04-30', 'ADMIN', '0'));

    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Sessão invalidada. Faça login novamente.');
    expect(mockPreview).not.toHaveBeenCalled();
  });

  it('[F02.1] deve recusar o cancelamento em massa com 401 quando a sessao admin foi revogada', async () => {
    mockFindUnique.mockResolvedValue({ id: 'admin-1', role: 'ADMIN', tokenVersion: 1 });

    const res = await POST(pedidoPost({ startDate: '2026-04-01', endDate: '2026-04-30', reason: 'Ferias' }, 'ADMIN', '0'));

    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Sessão invalidada. Faça login novamente.');
    expect(mockBulkCancel).not.toHaveBeenCalled();
  });
});

// GAP-008: a previa ordena startDate e endDate pelo INSTANTE, nao pelo texto, dentro
// do contrato aceito por BulkCancelSchema (date-only e ISO com sufixo Z). Offset de
// fuso diferente de Z cai no 400 do schema antes da comparacao; fica fora deste bloco.
describe('[GAP-008] GET bulk-cancel ordena por instante', () => {
  function pedidoPeriodo(startDate: string, endDate: string): NextRequest {
    return new NextRequest(
      'http://localhost/api/v1/sessions/bulk-cancel?' + new URLSearchParams({ startDate, endDate }),
      { headers: identidade('ADMIN') },
    );
  }

  beforeEach(() => {
    mockFindUnique.mockReset();
    mockFindUnique.mockImplementation(async ({ where }: { where: { id: string } }) => USUARIOS[where.id] ?? null);
    mockPreview.mockReset();
    mockPreview.mockResolvedValue({ sessionsToCancel: 2, slotsToBlock: 4 });
  });

  it('deve aceitar fracao de segundo posterior mesmo com o texto invertido (z-ms-valido)', async () => {
    const startDate = '2026-04-30T23:59:59Z';
    const endDate = '2026-04-30T23:59:59.500Z';

    const res = await GET(pedidoPeriodo(startDate, endDate));

    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({ data: { sessionsToCancel: 2, slotsToBlock: 4 }, error: null, message: null });
    expect(mockPreview).toHaveBeenCalledTimes(1);
    expect(mockPreview).toHaveBeenCalledWith({ startDate, endDate });
  });

  it('deve recusar fracao de segundo anterior mesmo com o texto em ordem (z-ms-invertido)', async () => {
    const res = await GET(pedidoPeriodo('2026-04-30T23:59:59.500Z', '2026-04-30T23:59:59Z'));

    expect(res.status).toBe(400);
    const corpo = await res.json();
    expect(corpo.error).toBe('Dados inválidos.');
    expect(corpo.message).toBe('endDate deve ser maior ou igual a startDate.');
    expect(mockPreview).not.toHaveBeenCalled();
  });

  it('deve aceitar date-only no mesmo instante do datetime inicial (z-vs-dateonly)', async () => {
    const startDate = '2026-04-30T00:00:00Z';
    const endDate = '2026-04-30';

    const res = await GET(pedidoPeriodo(startDate, endDate));

    expect(res.status).toBe(200);
    expect(mockPreview).toHaveBeenCalledTimes(1);
    expect(mockPreview).toHaveBeenCalledWith({ startDate, endDate });
  });

  it('deve manter o intervalo date-only funcionando (dateonly)', async () => {
    const startDate = '2026-04-01';
    const endDate = '2026-04-30';

    const res = await GET(pedidoPeriodo(startDate, endDate));

    expect(res.status).toBe(200);
    expect(mockPreview).toHaveBeenCalledTimes(1);
    expect(mockPreview).toHaveBeenCalledWith({ startDate, endDate });
  });
});
