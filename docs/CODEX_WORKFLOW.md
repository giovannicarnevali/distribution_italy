# Lavorare con Codex in distribution_italy

## Scopo

Il repository contiene il paper, i dati e gli script di replica. Il ruolo
predefinito è la revisione scientifica descritta in `AGENTS.md`. Su richiesta
dell'autore, Codex può svolgere anche verifiche empiriche e attività tecniche
circoscritte. Le scelte teoriche ed editoriali restano all'autore.

## Apertura

1. Leggere `docs/CONTEXT.md`, `docs/HANDOFF.md` e
   `docs/COLLABORATION.md`. Per attività mirate consultare anche i file pertinenti.
2. Controllare branch, stato Git e disponibilità dei file con `git status`.
3. Per una review verificare la versione indicata in HANDOFF usando nome,
   checksum disponibile, sezioni e abstract. Dichiarare la versione verificata.
   Se non coincide, segnalare la discrepanza prima di iniziare la review.
4. Distinguere i dati grezzi, i risultati derivati e i file illustrativi
   contrassegnati `_SIMULATO`.

## Competenze

- `review-scientifica` esamina argomentazione e interpretazione.
- `verifica-numerica` confronta testo, tabelle, script e dati.
- `verifica-econometrica` controlla specificazione e replica.
- `verifica-bibliografica` controlla citazioni e riferimenti.
- `ricerca-empirica` conduce un'estensione richiesta con output separati.

Le procedure sono in `.agents/skills/<nome>/SKILL.md`. Il nome e la
descrizione aiutano a selezionarle. Una richiesta esplicita può indicare
direttamente la procedura.

## Revisioni

Non modificare il paper durante una review. Restituire i rilievi ordinati per
gravità con posizione, citazione, tipo, proposta e verifica effettuata.
Dichiarare se una pagina, una fonte o una stima non è verificabile.
Rispettare le decisioni documentate in CONTEXT e segnalare nuovi elementi
sostanziali che le mettano in discussione.

## Attività tecniche richieste

Separare acquisizione, trasformazione, stima e output. Conservare i dati grezzi
e documentare fonti, vintage, campione, trasformazioni e comandi di replica.
Eseguire i controlli disponibili e distinguere codice scritto, eseguito e
validato. Presentare anche risultati contrari o inconcludenti.

Le estensioni empiriche possono essere raccolte in una proposta separata in
`docs/proposals/`, con script e output identificabili. Non modificare la
versione del paper senza richiesta esplicita. Per modifiche approvate al paper
seguire il protocollo di versionamento in COLLABORATION e HANDOFF.

Prima di commit, push o merge attendere la richiesta dell'autore. Non inserire
credenziali o chiavi API nei file versionati.

## Apertura su Windows

Clonare il repository solo se non è già presente sul PC. Per esempio in
PowerShell, dalla cartella in cui si conservano i repository

```powershell
git clone --branch codex/configurazione-agente https://github.com/giovannicarnevali/distribution_italy.git
cd distribution_italy
git status
```

Se esiste già una copia, entrare nella sua cartella e controllare prima
`git status`. Quando le modifiche locali sono al sicuro

```powershell
git fetch origin
git switch --track origin/codex/configurazione-agente
```

Se il branch locale esiste già, usare `git switch codex/configurazione-agente`.
Aprire poi la cartella del repository in Codex. Non è necessario caricare ZIP
quando Codex accede direttamente alla cartella.
