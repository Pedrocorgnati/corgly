// @vitest-environment node
import { afterEach, describe, expect, it, vi } from 'vitest';

/** Request como o standalone do Next o entrega atras do Passenger. */
const INTERNAL_REQUEST = new Request('https://localhost:3000/auth/magic-link/callback?token=x');

async function loadPublicUrl() {
  vi.resetModules();
  return (await import('./public-url')).publicUrl;
}

describe('publicUrl', () => {
  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it('em producao usa a origem publica configurada, nunca a do request interno', async () => {
    vi.stubEnv('NEXT_PUBLIC_APP_URL', 'https://corgly.vip');
    vi.stubEnv('NODE_ENV', 'production');
    const publicUrl = await loadPublicUrl();

    const url = publicUrl('/auth/onboarding', INTERNAL_REQUEST);

    expect(url.href).toBe('https://corgly.vip/auth/onboarding');
  });

  it('em producao preserva path e query do destino', async () => {
    vi.stubEnv('NEXT_PUBLIC_APP_URL', 'https://corgly.vip');
    vi.stubEnv('NODE_ENV', 'production');
    const publicUrl = await loadPublicUrl();

    const url = publicUrl('/admin/google-calendar?google=connected', INTERNAL_REQUEST);

    expect(url.origin).toBe('https://corgly.vip');
    expect(url.pathname).toBe('/admin/google-calendar');
    expect(url.searchParams.get('google')).toBe('connected');
  });

  it('fora de producao usa a origem da propria requisicao (porta de dev volatil)', async () => {
    vi.stubEnv('NEXT_PUBLIC_APP_URL', 'http://localhost:3000');
    vi.stubEnv('NODE_ENV', 'development');
    const publicUrl = await loadPublicUrl();

    const url = publicUrl('/unsubscribe', new Request('http://localhost:3007/api/v1/email/unsubscribe'));

    expect(url.href).toBe('http://localhost:3007/unsubscribe');
  });
});
