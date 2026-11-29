// @vitest-environment node
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { NextRequest } from 'next/server';

const mockGetIceServers = vi.hoisted(() => vi.fn());
const mockCheckRateLimit = vi.hoisted(() => vi.fn());
const mockFindUnique = vi.hoisted(() => vi.fn());

// requireAuth confere a versao do token no banco (F02.1).
vi.mock('@/lib/prisma', () => ({ prisma: { user: { findUnique: mockFindUnique } } }));

vi.mock('@/lib/auth', () => ({
  apiResponse: (data: unknown, error: string | null = null, message: string | null = null) => ({
    data,
    error,
    message,
  }),
}));

vi.mock('@/lib/iceServers', () => ({ getIceServers: mockGetIceServers }));
vi.mock('@/lib/rate-limit', () => ({
  RATE_LIMITS: { GENERAL: { maxRequests: 60, windowMs: 60_000 } },
  checkRateLimit: mockCheckRateLimit,
}));

import { GET } from './route';

/** Headers que o proxy injeta para uma sessao vigente (tokenVersion 0). */
function authHeaders(userId: string, tokenVersion = '0') {
  return { 'x-user-id': userId, 'x-user-role': 'STUDENT', 'x-token-version': tokenVersion };
}

function request(headers: Record<string, string> = {}) {
  return new NextRequest('http://localhost/api/v1/ice-config', {
    method: 'GET',
    headers,
  });
}

describe('GET /api/v1/ice-config', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockCheckRateLimit.mockResolvedValue({ allowed: true });
    mockGetIceServers.mockReturnValue([{ urls: 'stun:stun.l.google.com:19302' }]);
    mockFindUnique.mockResolvedValue({ id: 'user-1', role: 'STUDENT', tokenVersion: 0 });
  });

  it('gera ICE servers no servidor usando o usuario autenticado', async () => {
    const res = await GET(request({ ...authHeaders('user-1'), 'x-forwarded-for': '127.0.0.1' }), {});

    expect(res.status).toBe(200);
    expect(mockGetIceServers).toHaveBeenCalledWith('user-1');

    const body = await res.json();
    expect(body.data.iceServers).toEqual([{ urls: 'stun:stun.l.google.com:19302' }]);
  });

  it('limita abuso por identidade efetiva', async () => {
    mockCheckRateLimit.mockResolvedValue({ allowed: false });

    const res = await GET(request({ ...authHeaders('user-1'), 'x-forwarded-for': '127.0.0.1' }), {});

    expect(res.status).toBe(429);
    expect(mockGetIceServers).not.toHaveBeenCalled();
  });

  it('recusa sessao emitida antes de troca de senha (tokenVersion antigo) sem gerar ICE', async () => {
    mockFindUnique.mockResolvedValue({ id: 'user-1', role: 'STUDENT', tokenVersion: 1 });

    const res = await GET(request({ ...authHeaders('user-1', '0'), 'x-forwarded-for': '127.0.0.1' }), {});

    expect(res.status).toBe(401);
    expect(mockGetIceServers).not.toHaveBeenCalled();
    expect(mockCheckRateLimit).not.toHaveBeenCalled();
  });
});
