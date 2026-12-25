# Pendências humanas — ebook italiano

Não entram no PDF. Não foram inventadas.

- Revisão humana: a de falante nativo (português do Brasil) ocorreu em 2026-10-23 (o crédito do livro e o copy de venda já dizem isso); o nome do revisor fica em `REVISIONE_MADRELINGUA_PB.md`, a preencher pelo autor. A revisão editorial italiana continua pendente; o crédito do livro diz que ela ainda não ocorreu. O pacote `REVISIONE_EDITORIALE_IT.md` lista os trechos alterados.
- `[URL_AUDIO]`: só se sabe o domínio corgly.app. O caminho da página não consta.
- `[ACCESSO_AUDIO]`: aberto, login ou código da compra. Não decidido.
- `[VOCI_AUDIO]`: quantas vozes, se são nativas e de qual região. Não decidido. A nota de *s* em coda descreve São Paulo e Rio; não afirma qual cidade a pista grava.
- `[DISPONIBILITÀ_AUDIO]`: se o áudio já existe no lançamento. Não decidido.
- Conferência faixa a faixa com a transcrição: não feita. As 36 faixas marcadas com ▶ não foram gravadas (27 da passagem anterior + 9 novas desta rodada: 03-04, F-02, F-03, 05-02, 05-03, 07-04, 14-02, 14-03, D-01). O domínio do link é https://corgly.app. O caminho da página segue vazio. As leituras novas continuam pendentes em `research.md`.
- Reauditoria frase a frase de todas as fontes: não feita. Q-01/Q-02 releram as fontes de carga (F19, F41, F59, F60, F61, F63, F65, F67, F83, F84, F85, F86); uma varredura completa estudo por estudo continua pendente.
- Cópia de venda em `EBOOKS_PRIVATE_DIR`: a variável estava vazia em 2026-10-23. O PDF de leitura fica em Downloads e não entra no repositório. A cópia de venda é etapa separada de publicação.
- *gramado*: já redesenhado como pedaço de grama reconhecível (`illustrations/vocab/gramado.png`, RGBA). O item antigo ficou como `gramado-antes.png` fora do manifest.
- QR: não usados.
- `[ANNO]`, `[EDIZIONE]`, `[CONTATTO]`: o crédito diz que ano, edição e contato não estão nesta edição. Não há ISBN.
- Acessibilidade do PDF: não validada com veraPDF nem PAC nesta passagem. Não declarar o PDF acessível. A declaração PDF/UA-1 nos metadados não significa conformidade validada. `qpdf` não está instalado; a integridade foi verificada com Ghostscript `nullpage`, sem equivalência declarada.
- Direitos das ilustrações geradas e do banco `corgly-desktop/public`: não confirmados com assessoria. O crédito não afirma mais que as ilustrações são de Pedro Corgnati. `PENDENZE` anterior listava imagens de 2026-10-23 geradas pelo Codex; o registro completo está em `layout/imagens-log.csv` e `_originals/provenance.json`.
- Ano, edição e contato continuam fora do livro. Não há ISBN.
- Revisão nativa das frases novas de 2026-10-23 (cap. 8 e prova final) ainda não feita. Lista em `research.md`.
- O PDF tem 139 páginas (limite rígido do programa: ≤ 139; meta visual opcional 130–135). As quase-vazias foram absorvidas e a página órfã do cap. 7 eliminada; o acréscimo real de conteúdo (tabelas de áudio e legendas) ocupou o restante, compensado pela entrelinha do corpo em 1,30. Nenhuma página ficou abaixo de 40% de ocupação na medição final; `layout/qa/sparse-allowlist.json` não é mais necessário.
