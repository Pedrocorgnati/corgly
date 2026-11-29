// @vitest-environment node
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { NextRequest } from 'next/server';

/**
 * F02.1: a rota de cancelamento passa pelo requireAuth. Sessao emitida antes de
 * troca de senha (tokenVersion do JWT menor que o do banco) e recusada com 401
 * e o servico nunca e chamado, mesmo com assinatura valida no proxy.
 */

const mocks = vi.hoisted(() => ({
  cancel: vi.fn(),
  findUser: vi.fn(),
}));

vi.mock('@/services/session.service', () => ({
  sessionService: { cancel: mocks.cancel },
}));

vi.mock('@/lib/prisma', () => ({
  prisma: { user: { findUnique: mocks.findUser } },
}));

import { PATCH } from './route';

function request(headers: Record<string, string>, body: unknown = {}) {
  return new NextRequest('http://localhost/api/v1/sessions/sess-1/cancel', {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json', ...headers },
    body: JSON.stringify(body),
  });
}

const params = { params: Promise.resolve({ id: 'sess-1' }) };

describe('PATCH /api/v1/sessions/[id]/cancel', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mocks.cancel.mockResolvedValue({ id: 'sess-1', status: 'CANCELLED' });
  });

  it('recusa sessao emitida antes de troca de senha: 401 e nao cancela', async () => {
    mocks.findUser.mockResolvedValue({ id: 'user-1', role: 'STUDENT', tokenVersion: 1 });

    const res = await PATCH(
      request({ 'x-user-id': 'user-1', 'x-user-role': 'STUDENT', 'x-token-version': '0' }),
      params,
    );

    expect(res.status).toBe(401);
    const body = await res.json();
    expect(body.error).toBe('Sessão invalidada. Faça login novamente.');
    expect(mocks.cancel).not.toHaveBeenCalled();
  });

  it('sem os headers do proxy devolve 401 e nao cancela', async () => {
    const res = await PATCH(request({}), params);

    expect(res.status).toBe(401);
    expect(mocks.cancel).not.toHaveBeenCalled();
    expect(mocks.findUser).not.toHaveBeenCalled();
  });

  it('sessao vigente cancela com o id e o papel lidos do banco', async () => {
    mocks.findUser.mockResolvedValue({ id: 'user-1', role: 'STUDENT', tokenVersion: 1 });

    const res = await PATCH(
      request({ 'x-user-id': 'user-1', 'x-user-role': 'STUDENT', 'x-token-version': '1' }),
      params,
    );

    expect(res.status).toBe(200);
    expect(mocks.cancel).toHaveBeenCalledWith('sess-1', 'user-1', 'STUDENT', expect.any(Object));
  });
});
