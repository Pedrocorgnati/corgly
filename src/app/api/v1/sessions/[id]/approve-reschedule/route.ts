import { NextRequest, NextResponse } from 'next/server';
import { requireAdmin } from '@/lib/auth-guard';
import { sessionService } from '@/services/session.service';
import { apiResponse } from '@/lib/auth';
import { AppError } from '@/lib/errors';

/** PATCH /api/v1/sessions/[id]/approve-reschedule (ADMIN only) */
export async function PATCH(request: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireAdmin(request);
  if (auth instanceof NextResponse) return auth;

  try {
    const { id } = await params;
    const result = await sessionService.approveReschedule(id);
    return NextResponse.json(apiResponse(result, null, 'Reagendamento aprovado.'));
  } catch (err) {
    if (err instanceof AppError) {
      return NextResponse.json(apiResponse(null, err.message), { status: err.status });
    }
    return NextResponse.json(apiResponse(null, 'Erro interno.'), { status: 500 });
  }
}
