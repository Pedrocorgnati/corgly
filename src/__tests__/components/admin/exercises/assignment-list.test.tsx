import { render, screen, within } from '@testing-library/react';
import type { AnchorHTMLAttributes, PropsWithChildren } from 'react';
import { describe, expect, it, vi } from 'vitest';
import type { AdminExerciseDetail } from '@/actions/admin-exercises';

vi.mock('next/link', () => ({
  default: ({
    href,
    children,
    ...props
  }: PropsWithChildren<{ href: string } & AnchorHTMLAttributes<HTMLAnchorElement>>) => (
    <a href={href} {...props}>
      {children}
    </a>
  ),
}));

import { AssignmentList } from '@/components/admin/exercises/assignment-list';

const EXERCISE_ID = 'exercise-1';
const INTERNAL_TITLE = 'Present perfect: have/has';
const SUPPORT_LANGUAGE = 'pt-BR';

const exercise = {
  id: EXERCISE_ID,
  internalTitle: INTERNAL_TITLE,
  status: 'PUBLISHED',
  level: 1,
  supportLanguage: SUPPORT_LANGUAGE,
  items: [{ id: 'item-1' }, { id: 'item-2' }],
  subject: 'Inglês',
  timeEstimateMin: 10,
} as AdminExerciseDetail;

function renderList(activeCount = 3) {
  return render(<AssignmentList exercise={exercise} activeCount={activeCount} />);
}

describe('AssignmentList', () => {
  it('exibe o breadcrumb com Admin, Exercícios, o título do exercício e Liberações como página atual', () => {
    renderList();

    const breadcrumb = screen.getByTestId('exercise-assignments-breadcrumb');
    expect(breadcrumb.tagName).toBe('NAV');
    expect(breadcrumb).toHaveAccessibleName('Breadcrumb');
    expect(within(breadcrumb).getByRole('link', { name: 'Admin' })).toHaveAttribute(
      'href',
      '/admin/dashboard',
    );
    expect(
      within(breadcrumb).getByRole('link', { name: 'Exercícios' }),
    ).toHaveAttribute('href', '/admin/exercises');
    expect(
      within(breadcrumb).getByRole('link', { name: INTERNAL_TITLE }),
    ).toHaveAttribute('href', `/admin/exercises/${EXERCISE_ID}`);
    expect(within(breadcrumb).getByText('Liberações')).toHaveAttribute(
      'aria-current',
      'page',
    );
  });

  it('exibe o idioma do conteúdo como informativo, sem restringir alunos', () => {
    renderList();

    const languageInfo = screen.getByTestId('exercise-support-language-info');
    expect(
      within(languageInfo).getByText('Idioma do conteúdo (informativo)'),
    ).toBeInTheDocument();
    expect(within(languageInfo).getByText(SUPPORT_LANGUAGE)).toBeInTheDocument();
    expect(
      within(languageInfo).getByText(
        'Não restringe quais alunos podem receber este exercício.',
      ),
    ).toBeInTheDocument();
  });

  it('exibe a contagem de alunos liberados no painel de informações', () => {
    renderList(7);

    const infoPanel = screen.getByTestId('exercise-info-panel');
    expect(within(infoPanel).getByText('Alunos liberados')).toBeInTheDocument();
    expect(within(infoPanel).getByText('7')).toBeInTheDocument();
  });
});
