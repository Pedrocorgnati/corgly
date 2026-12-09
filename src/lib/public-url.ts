import { APP_URL } from '@/lib/constants';

/**
 * @module lib/public-url
 * URL absoluta entregue ao navegador quando um Route Handler redireciona.
 */

/**
 * Monta a URL publica de `path` para o redirect de um Route Handler.
 *
 * Em PRODUCAO a origem de `request.url` nunca vale: o servidor standalone do
 * Next atras do Passenger monta essa URL com o hostname e a porta internos
 * (`https://localhost:3000/...`). Em 2026-12-09, no corgly.vip, o callback do
 * link magico criava a sessao e mandava o navegador para
 * `https://localhost:3000/auth/onboarding`; o callback do Google Calendar e o
 * descadastro de e-mail tinham o mesmo defeito. Vale a origem publica
 * configurada (`APP_URL`, de `NEXT_PUBLIC_APP_URL`, inlineada no build), a mesma
 * que vai nos links dos e-mails. O header `Host` tambem nao vale: chega do
 * cliente.
 *
 * FORA de producao a porta de dev e volatil (`next dev -p 3007`, E2E em porta
 * livre), entao vale a origem da propria requisicao, como em `internalApiOrigin`.
 */
export function publicUrl(path: string, request: Request): URL {
  const base = process.env.NODE_ENV === 'production' ? APP_URL : request.url;
  return new URL(path, base);
}
