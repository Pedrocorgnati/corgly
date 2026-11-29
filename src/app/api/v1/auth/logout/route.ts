import { NextRequest, NextResponse } from 'next/server';
import { clearAuthCookie, apiResponse } from '@/lib/auth';
import { authService } from '@/services/auth.service';
import { requireAuth } from '@/lib/auth-guard';

/** POST /api/v1/auth/logout */
export async function POST(request: NextRequest) {
  // So uma sessao vigente (tokenVersion igual ao do banco) incrementa a versao.
  // Token ja revogado nao revoga de novo as sessoes atuais do usuario; o logout
  // em si continua idempotente: limpa o cookie e responde 200 nos dois casos.
  const auth = await requireAuth(request);

  if (!(auth instanceof NextResponse)) {
    // Incrementa tokenVersion para invalidar todos os tokens JWT desta sessão
    await authService.logout(auth.id).catch(() => null);
  }

  const response = NextResponse.json(apiResponse(null, null, 'Logout realizado.'));
  clearAuthCookie(response);
  return response;
}
