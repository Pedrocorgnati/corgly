// Ebook real de estrategia de portugues brasileiro para falantes de ingles.
// Entrada do catalogo: uma linha nova no registro de content/ebooks.
import type { EbookCatalogInput } from '../../../src/lib/ebooks/schema';

import { brazilianPortugueseForEnglishSpeakersCopy } from './copy';
import cover from './sales/cover.webp';

export const brazilianPortugueseForEnglishSpeakersInput: EbookCatalogInput = {
  slug: 'brazilian-portuguese-for-english-speakers',
  title: 'Brazilian Portuguese for English Speakers: A Strategy Guide for False Beginners',
  audience:
    'English-speaking adult false beginners who already had contact with an app or a course and now need clear priorities and contrastive explanations',
  locale: 'en',
  unitAmount: 1990,
  currency: 'usd',
  stripePriceEnv: {
    test: 'STRIPE_PRICE_EBOOK_BRAZILIAN_PORTUGUESE_FOR_ENGLISH_SPEAKERS_TEST',
    live: 'STRIPE_PRICE_EBOOK_BRAZILIAN_PORTUGUESE_FOR_ENGLISH_SPEAKERS_LIVE',
  },
  pdfFile: 'brazilian-portuguese-for-english-speakers.pdf',
  images: {
    cover: {
      // Mapeamento estrito: nunca espalhar o StaticImageData (blur* reprovaria).
      src: cover.src,
      width: cover.width,
      height: cover.height,
      alt: 'A teaching diagram of a notebook linking information, organize and message to informação, organizar and mensagem',
    },
  },
  copy: brazilianPortugueseForEnglishSpeakersCopy,
};
