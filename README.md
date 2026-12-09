# keepalive-pw28

Sveglia per la dashboard https://segmentazione-clientela-pw28.streamlit.app/
(Streamlit Community Cloud la mette in sospensione dopo un periodo di inattività).

## Cosa fa
Una GitHub Action apre la pagina con un browser headless: se l'app dorme clicca
"Yes, get this app back up!" e aspetta fino a 3 minuti che riparta; se è già sveglia
non fa nulla. Alla fine esegue `gh workflow enable keepalive.yml`, così GitHub non
disattiva il workflow dopo 60 giorni di inattività del repo (nessun commit).

## Frequenza
Due volte al giorno: 07:15 e 19:15 UTC (il secondo orario copre i run che GitHub salta).
Lancio manuale: Actions → keepalive → Run workflow.

## Errori
Se l'app non si sveglia il run fallisce (exit 1) e GitHub manda la mail standard
"Run failed" all'account del repo (serve avere le notifiche Actions attive in
GitHub → Settings → Notifications → Actions).

## Riattivarlo a mano
Se il workflow risulta disattivato: Actions → keepalive → "Enable workflow".
Per spegnerlo: Actions → keepalive → "Disable workflow".

Nessun segreto o dato personale nel repo; permessi: `contents: read`, `actions: write`.
