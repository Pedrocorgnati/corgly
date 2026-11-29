import { NextRequest, NextResponse } from 'next/server';
import { authService } from '@/services/auth.service';
import { apiResponse } from '@/lib/auth';
import { requireAuth } from '@/lib/auth-guard';

/** POST /api/v1/auth/onboarding — mark onboarding as complete */
export async function POST(request: NextRequest) {
  const auth = await requireAuth(request);
  if (auth instanceof NextResponse) return auth;
  const userId = auth.id;

  try {
    await authService.completeOnboarding(userId);
    return NextResponse.json(apiResponse(null, null, 'Onboarding concluído.'));
  } catch {
    return NextResponse.json(apiResponse(null, 'Erro interno.'), { status: 500 });
  }
}
