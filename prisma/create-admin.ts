/**
 * Cria usuario admin inicial para migrations.
 * Executar uma vez: npx tsx prisma/create-admin.ts
 */

import { PrismaClient, UserRole, SupportedLanguage } from '@prisma/client';
import { hash } from 'bcryptjs';

import { readAdminSeedCredentials } from './seed-env';

const prisma = new PrismaClient();

async function main() {
  // Credenciais do admin vem do ambiente (F02.2); variavel ausente falha aqui,
  // antes de qualquer consulta ou escrita no banco.
  const { email, password } = readAdminSeedCredentials();

  const existingAdmin = await prisma.user.findFirst({
    where: { role: UserRole.ADMIN },
  });

  if (existingAdmin) {
    console.log(`Admin ja existe: ${existingAdmin.id}`);
    return;
  }

  const passwordHash = await hash(password, 10);

  const admin = await prisma.user.create({
    data: {
      email,
      passwordHash,
      name: 'Admin',
      role: UserRole.ADMIN,
      timezone: 'America/Sao_Paulo',
      preferredLanguage: SupportedLanguage.PT_BR,
      emailConfirmed: true,
    },
  });

  console.log(`Admin criado: ${admin.id}`);
}

main()
  .catch((e) => {
    console.error('Erro:', e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });