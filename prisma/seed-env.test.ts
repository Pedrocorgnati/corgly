import { describe, expect, it } from 'vitest'

import { readAdminSeedCredentials } from './seed-env'

// Valores ficticios montados em tempo de execucao: o teste nao carrega credencial real.
const EMAIL = ['admin', 'example.invalid'].join('@')
const PASSWORD = `pw-${'fixture'}-${42}`

describe('readAdminSeedCredentials', () => {
  it('devolve e-mail e senha quando as duas variaveis existem', () => {
    const env = { SEED_ADMIN_EMAIL: EMAIL, SEED_ADMIN_PASSWORD: PASSWORD }
    expect(readAdminSeedCredentials(env)).toEqual({ email: EMAIL, password: PASSWORD })
  })

  it('lanca nomeando SEED_ADMIN_EMAIL quando o e-mail falta', () => {
    expect(() => readAdminSeedCredentials({ SEED_ADMIN_PASSWORD: PASSWORD })).toThrow(
      /SEED_ADMIN_EMAIL/,
    )
  })

  it('lanca nomeando SEED_ADMIN_PASSWORD quando a senha falta', () => {
    expect(() => readAdminSeedCredentials({ SEED_ADMIN_EMAIL: EMAIL })).toThrow(
      /SEED_ADMIN_PASSWORD/,
    )
  })

  it('lanca quando o valor e so espacos', () => {
    expect(() =>
      readAdminSeedCredentials({ SEED_ADMIN_EMAIL: EMAIL, SEED_ADMIN_PASSWORD: '   ' }),
    ).toThrow(/SEED_ADMIN_PASSWORD/)
    expect(() =>
      readAdminSeedCredentials({ SEED_ADMIN_EMAIL: '\t ', SEED_ADMIN_PASSWORD: PASSWORD }),
    ).toThrow(/SEED_ADMIN_EMAIL/)
  })

  it('a mensagem de erro nao expoe o valor da variavel presente', () => {
    let message = ''
    try {
      readAdminSeedCredentials({ SEED_ADMIN_EMAIL: EMAIL })
    } catch (err) {
      message = (err as Error).message
    }
    expect(message).toContain('SEED_ADMIN_PASSWORD')
    expect(message).not.toContain(EMAIL)

    try {
      readAdminSeedCredentials({ SEED_ADMIN_PASSWORD: PASSWORD })
    } catch (err) {
      message = (err as Error).message
    }
    expect(message).toContain('SEED_ADMIN_EMAIL')
    expect(message).not.toContain(PASSWORD)
  })
})
