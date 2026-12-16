# Guida alla riflessione individuale (1–2 pagine a testa)

Questa parte la scrive **ognuno di voi da solo**, con le sue opinioni: per questo
non c'è una bozza, solo domande guida e spunti. Le tre sezioni sono quelle chieste
nella slide "The Reports". Scrivetela in inglese, come il resto del report.

## 1. Implementation: spiegate le scelte e proponete miglioramenti

- Perché le espressioni facciali e non, per esempio, il turn-taking? Il paper del
  docente (Frederiksen & Stoy, MOAM) dice che i robot usano poche modalità
  espressive alla volta.
- Perché far scegliere l'espressione all'LLM invece che a regole scritte a mano?
  Pro: segue il contenuto della risposta. Contro: dipende da quanto bene il modello
  rispetta il formato.
- Limiti che abbiamo visto davvero:
  - Il modello da 4B usa troppo PLAYFUL e a volte conferma l'ordine prima del
    tempo.
  - Nel pilota non ha mai usato SURPRISED.
  - Con l'espressione APOLOGETIC la bocca resta lo sprite sorridente, perché
    l'animazione del parlato non è stata toccata.
  - L'espressione si vede solo mentre il robot parla.
- Senza il pilota la manipolazione sarebbe stata debole: con la cronologia
  salvata senza tag, solo 19 risposte su 34 avevano il tag.
- Miglioramenti possibili:
  - Mantenere l'espressione anche mentre il robot ascolta.
  - Animare le transizioni tra un'espressione e l'altra.
  - Disegnare sprite dedicati.
  - Riattivare il segnale dalla camera (l'espressione del cliente) per rispecchiare
    le emozioni.
  - Usare il MAR per ridurre i 3 s di attesa.
  - Far seguire con gli occhi la testa del cliente (`set_eye_position` non viene
    mai chiamato).

## 2. Experiment: ipotesi, giustificazione, alternative, fattori esterni

- Spiegate H1–H3. Perché vi aspettate più antropomorfismo e animacy che
  intelligenza?
- **Si poteva fare diversamente?**
  - Between-subjects: niente effetti d'ordine, ma servono molti più partecipanti.
  - Uno studio sul campo in un bar vero.
  - Un design ABA.
  - Un Wizard-of-Oz per eliminare la variabilità dell'LLM.
- **Fattori esterni che possono influenzare il risultato:**
  - Novità ed effetti d'ordine: la seconda volta si sa già cosa aspettarsi.
  - Errori di trascrizione e attese di 3–5 s, che probabilmente pesano più della
    faccia.
  - Il campione: studenti di informatica che conoscono già gli LLM.
  - Demand characteristics: in un design within-subjects i partecipanti possono
    intuire cosa cambia.
  - Gli sperimentatori sono anche gli sviluppatori.
  - La variabilità delle risposte dell'LLM tra una sessione e l'altra.
  - Rumore e luce nella stanza (vedete le note di sessione).
- **Altre variabili dipendenti utili:**
  - Misure comportamentali: quante volte il partecipante sorride o guarda lo
    schermo (servirebbe registrare video).
  - Tempo per completare l'ordine.
  - Fiducia (trust).
  - Il riconoscimento delle singole espressioni ("che emozione mostrava?").
- **Altre condizioni possibili:**
  - Espressioni casuali, per distinguere l'effetto della *congruenza* da quello
    della semplice *presenza* di espressioni.
  - Espressioni senza LLM.
  - Solo voce, senza faccia.

## 3. Results discussion: cosa significano i risultati

- Si possono confermare o rifiutare le ipotesi? Ricordate che con N ≈ 12–16 un
  risultato nullo **non** dimostra che l'effetto non esiste.
- Il manipulation check è riuscito? Se no, i risultati del Godspeed non si possono
  attribuire alle espressioni.
- C'erano effetti d'ordine? Cosa dicono i log: l'LLM si è comportato in modo
  simile nelle due condizioni (stesso mix di tag e stessa latenza)?
- Ci sono risultati inattesi? Per esempio una Perceived Safety più bassa con le
  espressioni, o un'alpha bassa su qualche scala (succede spesso con la scala
  Safety).
- Collegate i risultati alle letture del corso: Godspeed (Bartneck et al.),
  antropomorfismo e aspettative (Duffy, "Fundamental issues"), MOAM (Frederiksen &
  Stoy), timing dei turni (Skantze), metodi (Hoffman & Zhao).
- Che studio fareste adesso? Per esempio un confronto tra espressioni congruenti
  ed espressioni casuali, oppure lo stesso studio con il turn-taking migliorato.

## Materiale da usare

- `analysis/results/summary.md` e i grafici
- `analysis/results/open_answers.csv`: citazioni anonime dei partecipanti
- le note di sessione
- `advanced_topics_HRI_assignment/CHANGES.md`: la storia di tutte le modifiche
