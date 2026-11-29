/**
 * Credenciais do administrador usadas por prisma/seed.ts e prisma/create-admin.ts.
 *
 * Os valores vem SEMPRE do ambiente (F02.2): nenhum e-mail ou senha de admin fica
 * literal no repositorio. Variavel ausente ou so com espacos interrompe o script
 * antes de qualquer escrita no banco, com mensagem que nomeia a variavel e nunca
 * expoe valor algum. Sem default e sem fallback.
 */

export const ADMIN_EMAIL_ENV = 'SEED_ADMIN_EMAIL'
export const ADMIN_PASSWORD_ENV = 'SEED_ADMIN_PASSWORD'

type EnvSource = Readonly<Record<string, string | undefined>>

export interface AdminSeedCredentials {
  email: string
  password: string
}

function requireEnv(env: EnvSource, name: string): string {
  const value = env[name]
  if (value === undefined || value.trim() === '') {
    throw new Error(`Variavel de ambiente ${name} ausente: defina-a antes de rodar o seed`)
  }
  return value
}

export function readAdminSeedCredentials(
  env: EnvSource = process.env,
): AdminSeedCredentials {
  return {
    email: requireEnv(env, ADMIN_EMAIL_ENV),
    password: requireEnv(env, ADMIN_PASSWORD_ENV),
  }
}
