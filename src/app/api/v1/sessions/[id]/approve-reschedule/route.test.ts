// @vitest-environment node
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { NextRequest } from 'next/server';

const mockFindUnique = vi.hoisted(() => vi.fn());
const mockApproveReschedule = vi.hoisted(() => vi.fn());

// requireAdmin confere a versao do token no banco (F02.1).
vi.mock('@/lib/prisma', () => ({ prisma: { user: { findUnique: mockFindUnique } } }));

vi.mock('@/lib/auth', () => ({
  apiResponse: (data: unknown, error: string | null = null, message: string | null = null) => ({
    data,
    error,
    message,
  }),
}));

vi.mock('@/services/session.service', () => ({
  sessionService: { approveReschedule: mockApproveReschedule },
}));

import { PATCH } from './route';

/** Headers que o proxy injeta a partir do JWT verificado. */
function pedido(userId: string, role: string, tokenVersion = '0'): NextRequest {
  return new NextRequest('http://localhost/api/v1/sessions/sess-1/approve-reschedule', {
    method: 'PATCH',
    headers: { 'x-user-id': userId, 'x-user-role': role, 'x-token-version': tokenVersion },
  });
}

const params = { params: Promise.resolve({ id: 'sess-1' }) };

describe('PATCH /api/v1/sessions/[id]/approve-reschedule (F02.1)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('deve aprovar o reagendamento para admin com sessao vigente', async () => {
    mockFindUnique.mockResolvedValue({ id: 'admin-1', role: 'ADMIN', tokenVersion: 0 });
    mockApproveReschedule.mockResolvedValue({ id: 'sess-1', status: 'SCHEDULED' });

    const res = await PATCH(pedido('admin-1', 'ADMIN'), params);

    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({
      data: { id: 'sess-1', status: 'SCHEDULED' },
      error: null,
      message: 'Reagendamento aprovado.',
    });
    expect(mockApproveReschedule).toHaveBeenCalledWith('sess-1');
  });

  it('deve recusar aluno com 403', async () => {
    mockFindUnique.mockResolvedValue({ id: 'student-1', role: 'STUDENT', tokenVersion: 0 });

    const res = await PATCH(pedido('student-1', 'STUDENT'), params);

    expect(res.status).toBe(403);
    expect((await res.json()).error).toBe('Acesso restrito a administradores.');
    expect(mockApproveReschedule).not.toHaveBeenCalled();
  });

  it('deve recusar com 401 a sessao admin emitida antes da troca de senha ou revogacao', async () => {
    mockFindUnique.mockResolvedValue({ id: 'admin-1', role: 'ADMIN', tokenVersion: 1 });

    const res = await PATCH(pedido('admin-1', 'ADMIN', '0'), params);

    expect(res.status).toBe(401);
    expect((await res.json()).error).toBe('Sessão invalidada. Faça login novamente.');
    expect(mockApproveReschedule).not.toHaveBeenCalled();
  });
});
