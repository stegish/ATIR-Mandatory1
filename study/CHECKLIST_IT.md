# Checklist operativa (per voi due)

## A. Preparazione (≈ 1–2 ore)

- [ ] **Provate il robot dal vivo**:
  ```
  cd advanced_topics_HRI_assignment
  python main.py --participant test --condition improved
  ```
  Controllate che:
  - il saluto parta circa 1 s dopo che vi sedete davanti;
  - le espressioni si vedano quando parla;
  - **B** lasci la faccia neutra;
  - **R** ricominci con il saluto.

  Se il microfono non va: `python main.py --list-mics` e poi `--mic <numero>`.
  Sul portatile di chi farà lo studio, ricontrollate il microfono.
- [ ] Scegliete chi fa il **facilitatore** e chi l'**operatore**, e non cambiate
  mai ruolo.
- [ ] Create i 3 Google Form copiando `questionnaires.md` **nello stesso ordine**.
  Le voci Godspeed vanno senza i nomi delle categorie.
- [ ] Stampate per ogni partecipante:
  - il consenso (`consent_form.md`, con nomi, e-mail e data di consegna compilati);
  - le due carte ordine (`order_cards.md`);
  - un foglio note (`session_notes_template.md`).
- [ ] Prenotate una stanza tranquilla e segnate sul pavimento il punto della sedia
  (circa 70 cm dallo schermo).
- [ ] **Pilota** con 1–2 persone (che non contano). Fate tutto il protocollo,
  cronometrate, poi lanciate `python analysis/analyze.py` per vedere che i dati
  vengono letti.
- [ ] Dopo il pilota non toccate più il codice. Mettete il tag con
  `git tag study-v1` e fate un commit di eventuali correzioni **prima** di questo
  passaggio.

## B. Raccolta dati

- [ ] Reclutate **12 o 16 persone** (multiplo di 4). Assegnate gli ID **in ordine**
  (P01, P02, ...), secondo `counterbalancing.csv`. Non scegliete voi chi va in
  quale gruppo.
- [ ] Per ogni partecipante seguite `experimenter_script.md` parola per parola.
- [ ] Non dite mai "improved", "versione migliore" o "espressioni" prima del
  debriefing.
- [ ] Ogni deviazione va nel foglio note.

## C. Analisi

- [ ] Scaricate i CSV dei 3 form in `study/data/` come `pre.csv`, `post.csv` e
  `final.csv`. In `final.csv`, la colonna della preferenza deve contenere `1`, `2`
  o `none`.
- [ ] `python analysis/analyze.py`, oppure `--exclude P0x` per escludere sessioni
  non valide, motivandolo nel report.
- [ ] Risultati in `analysis/results/summary.md`, grafici in
  `analysis/results/*.png`.

## D. Report

- [ ] Completate `report/shared_report_draft.md`: riempite le parti tra [parentesi]
  con i numeri di `summary.md`. Ricordate che nella parte condivisa i risultati si
  presentano senza discuterli.
- [ ] Ognuno scrive la sua riflessione individuale seguendo
  `report/individual_reflection_guide.md`.
- [ ] Verificate le regole del corso sull'uso dell'AI nei report e, se richiesto,
  dichiaratelo.
- [ ] Rileggete le richieste della slide "The Reports": 2–3 pagine per la parte
  condivisa e 1–2 a testa per quelle individuali.
