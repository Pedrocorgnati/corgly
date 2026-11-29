import { NextRequest, NextResponse } from 'next/server';
import { apiResponse } from '@/lib/auth';
import { withApiHandler } from '@/lib/api-handler';
import { requireAuth } from '@/lib/auth-guard';
import { getIceServers } from '@/lib/iceServers';
import { checkRateLimit, RATE_LIMITS } from '@/lib/rate-limit';

/**
 * GET /api/v1/ice-config
 *
 * Gera a configuracao STUN/TURN no servidor para manter secrets TURN e imports
 * server-only fora do grafo de componentes client.
 */
export const GET = withApiHandler(async (request: NextRequest) => {
  // Rota autenticada (fora dos prefixos publicos do proxy): as credenciais TURN
  // sao emitidas por usuario, entao sessao revogada nao recebe ICE config.
  const auth = await requireAuth(request);
  if (auth instanceof NextResponse) return auth;
  const userId = auth.id;
  const ip = request.headers.get('x-forwarded-for') ?? 'unknown';
  const rl = await checkRateLimit(`ice-config:${userId}:${ip}`, RATE_LIMITS.GENERAL);

  if (!rl.allowed) {
    return NextResponse.json(
      apiResponse(null, 'Muitas solicitacoes. Aguarde um instante.'),
      { status: 429, headers: { 'Retry-After': '60' } },
    );
  }

  return NextResponse.json(apiResponse({ iceServers: getIceServers(userId) }));
});
