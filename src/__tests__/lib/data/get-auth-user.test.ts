// @vitest-environment node
import { describe, it, expect, vi, beforeEach } from 'vitest';

/**
 * F02.1: o gate de sessao dos Server Components (`getAuthUser`) compara a versao
 * do token com `User.tokenVersion`, como o `requireAuth`. Sessao emitida antes de
 * troca de senha ou revogacao devolve null mesmo com assinatura valida.
 */

const cookieGet = vi.fn();
vi.mock('next/headers', () => ({
  cookies: vi.fn(async () => ({ get: cookieGet })),
}));

vi.mock('@/lib/auth', () => ({
  COOKIE_NAME: 'corgly_token',
  verifyJWT: vi.fn(),
}));

vi.mock('@/lib/prisma', () => ({
  prisma: { user: { findUnique: vi.fn() } },
}));

vi.mock('@/services/auth.service', () => ({
  authService: { getMe: vi.fn() },
}));

vi.mock('@/services/credit.service', () => ({
  creditService: { getBalance: vi.fn() },
}));

import { verifyJWT } from '@/lib/auth';
import { prisma } from '@/lib/prisma';
import { authService } from '@/services/auth.service';
import { creditService } from '@/services/credit.service';
import { getAuthUser } from '@/lib/data/auth';

const mockVerify = vi.mocked(verifyJWT);
const mockFindUnique = vi.mocked(prisma.user.findUnique);
const mockGetMe = vi.mocked(authService.getMe);
const mockBalance = vi.mocked(creditService.getBalance);

const ME = {
  id: 'user-1',
  name: 'Aluno',
  email: 'aluno@example.test',
  role: 'STUDENT',
  timezone: 'America/Sao_Paulo',
  emailConfirmed: true,
};

describe('getAuthUser compara tokenVersion (F02.1)', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    cookieGet.mockReturnValue({ value: 'token-assinado' });
    mockGetMe.mockResolvedValue(ME as never);
    mockBalance.mockResolvedValue(3 as never);
  });

  it('devolve null para sessao emitida antes de troca de senha (versao do token menor que a do banco)', async () => {
    mockVerify.mockReturnValue({ sub: 'user-1', role: 'STUDENT', version: 0 } as never);
    mockFindUnique.mockResolvedValue({ tokenVersion: 1 } as never);

    await expect(getAuthUser()).resolves.toBeNull();
    expect(mockGetMe).not.toHaveBeenCalled();
    expect(mockBalance).not.toHaveBeenCalled();
  });

  it('devolve null quando o usuario do token nao existe mais', async () => {
    mockVerify.mockReturnValue({ sub: 'user-1', role: 'STUDENT', version: 0 } as never);
    mockFindUnique.mockResolvedValue(null);

    await expect(getAuthUser()).resolves.toBeNull();
    expect(mockGetMe).not.toHaveBeenCalled();
  });

  it('devolve o usuario quando a versao do token e a do banco coincidem', async () => {
    mockVerify.mockReturnValue({ sub: 'user-1', role: 'STUDENT', version: 2 } as never);
    mockFindUnique.mockResolvedValue({ tokenVersion: 2 } as never);

    await expect(getAuthUser()).resolves.toEqual({ ...ME, creditBalance: 3 });
    expect(mockFindUnique).toHaveBeenCalledWith({
      where: { id: 'user-1' },
      select: { tokenVersion: true },
    });
  });

  it('nao expoe tokenVersion no usuario devolvido', async () => {
    mockVerify.mockReturnValue({ sub: 'user-1', role: 'STUDENT', version: 2 } as never);
    mockFindUnique.mockResolvedValue({ tokenVersion: 2 } as never);

    const user = await getAuthUser();
    expect(user).not.toHaveProperty('tokenVersion');
  });

  it('devolve null sem consultar o banco quando nao ha cookie', async () => {
    cookieGet.mockReturnValue(undefined);

    await expect(getAuthUser()).resolves.toBeNull();
    expect(mockFindUnique).not.toHaveBeenCalled();
  });
});
