# keepalive-pw28

Sveglia giornaliera per la dashboard https://segmentazione-clientela-pw28.streamlit.app/
(Streamlit Community Cloud la mette in sospensione dopo un periodo di inattività).

Ogni giorno alle 07:15 UTC una GitHub Action apre la pagina con un browser headless:
se l'app dorme clicca "Yes, get this app back up!" e aspetta fino a 3 minuti che riparta;
se è già sveglia non fa nulla. Il run fallisce (rosso) se l'app non si sveglia.
Si può lanciare anche a mano da Actions → keepalive → Run workflow.

Nessun segreto o dato personale: il workflow ha solo `contents: read`.

**Nota:** GitHub disattiva i workflow schedulati dopo 60 giorni senza attività nel repo.
Se succede, riattivalo da Actions → keepalive → "Enable workflow".
Per spegnere la sveglia: Actions → keepalive → "Disable workflow".
