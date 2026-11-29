import { NextRequest, NextResponse } from 'next/server';
import { notesUpsertSchema } from '@/schemas/notes.schema';
import { getPayloadFromRequest, apiResponse } from '@/lib/auth';
import { prisma } from '@/lib/prisma';
import { logger } from '@/lib/logger';

/**
 * Titular da sessao, com a versao do token conferida no banco.
 *
 * Esta rota vive sob o prefixo publico `/api/v1/content` do proxy, que por isso
 * NAO injeta `x-user-id` / `x-token-version`: o `requireAuth` nao se aplica e o
 * JWT e decodificado aqui. So a assinatura nao basta (F02.1): token emitido
 * antes de troca de senha ou revogacao tem `version` menor que
 * `User.tokenVersion` e e recusado como nao autenticado.
 */
async function resolveAuthenticatedUserId(request: NextRequest): Promise<string | null> {
  const payload = getPayloadFromRequest(request);
  if (!payload) return null;

  const user = await prisma.user.findUnique({
    where: { id: payload.sub },
    select: { tokenVersion: true },
  });
  if (!user || user.tokenVersion !== payload.version) return null;

  return payload.sub;
}

/** GET /api/v1/content/[id]/notes — fetch user notes for a content item */
export async function GET(request: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  const userId = await resolveAuthenticatedUserId(request);
  if (!userId) {
    return NextResponse.json(apiResponse(null, 'Não autenticado.'), { status: 401 });
  }

  const { id } = await params;

  // MVP: return empty notes — replace with DB query when ready
  return NextResponse.json(
    apiResponse({
      contentId: id,
      userId,
      content: '',
      updatedAt: new Date().toISOString(),
    }),
  );
}

/** PUT /api/v1/content/[id]/notes — upsert user notes for a content item */
export async function PUT(request: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  const userId = await resolveAuthenticatedUserId(request);
  if (!userId) {
    return NextResponse.json(apiResponse(null, 'Não autenticado.'), { status: 401 });
  }

  const { id } = await params;

  try {
    const body = await request.json();
    const parsed = notesUpsertSchema.safeParse(body);
    if (!parsed.success) {
      return NextResponse.json(
        apiResponse(null, 'Dados inválidos.', parsed.error.issues[0]?.message ?? null),
        { status: 400 },
      );
    }

    // MVP: acknowledge save without persisting — replace with DB upsert when ready
    return NextResponse.json(
      apiResponse({
        contentId: id,
        userId,
        content: parsed.data.content,
        updatedAt: new Date().toISOString(),
      }),
    );
  } catch (err) {
    logger.error('PUT /api/v1/content/[id]/notes', { action: 'notes.upsert' }, err);
    return NextResponse.json(apiResponse(null, 'Erro interno.'), { status: 500 });
  }
}
