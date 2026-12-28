# eneamanzi.github.io

Sito personale di Enea Manzi — [eneamanzi.github.io](https://eneamanzi.github.io) — basato sul tema Jekyll [al-folio](https://github.com/alshedivat/al-folio) (v1.x, architettura "thin starter + gem").

Questo file è la documentazione **personale** del repo: cosa c'è di reale, cosa arriva da altrove, dove guardare per cambiare qualcosa. Il README originale del tema (badge/community/star history di al-folio, non specifico di questo sito) è stato spostato in [`README.al-folio.md`](README.al-folio.md) — utile se cerchi la documentazione generale di al-folio, non per capire questo sito.

## Single Source of Truth: la maggior parte del contenuto non si modifica qui

Il CV, i progetti e le pubblicazioni **non si editano in questo repo**. Vivono nel repo separato `Curriculum-Vitae` (privato), sotto `data/*.json`, e da lì una CI li genera e li pusha qui automaticamente:

| File in questo repo                       | Generato da                                                                     | Editabile qui?                                                                                                                                   |
| ----------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `assets/pdf/cv_all_moderncv.pdf`          | `Curriculum-Vitae` → `build-and-publish.yml`                                    | ❌ mai                                                                                                                                           |
| `_data/socials.yml`                       | `Curriculum-Vitae` → `build_website.py`                                         | ❌ mai                                                                                                                                           |
| `_bibliography/papers.bib`                | `Curriculum-Vitae` → `build_website.py`                                         | ❌ mai                                                                                                                                           |
| `_projects/<id>.md`                       | `scaffold_project_pages.py`, eseguito dalla CI del repo CV                      | ✅ il testo della pagina; titolo, descrizione, `importance` e `category` seguono i dati                                                          |
| `_data/coauthors.yml`, `_data/venues.yml` | —                                                                               | ✅ sempre, a mano — sono preferenze di rendering (link/colori), non fatti del CV                                                                 |
| `_data/cv/*.json`                         | `Curriculum-Vitae` → `build_website.py` (copie di `data/`)                      | ❌ mai; nelle pagine si usano con `{{ site.data.cv.personal.summary }}`                                                                          |
| `assets/img/cv_pic_resized.png`           | `Curriculum-Vitae` → `data/img/`                                                | ❌ mai                                                                                                                                           |
| `_pages/about.md`                         | testo da `personal.json` e `interests.json` in `_data/cv/`                      | ✅ solo impaginazione; il testo si cambia in `data/10-personal.json` e `data/25-interests.json`; lab, dipartimento e università sono scritti qui |
| `_pages/career.md`                        | lauree e ricerca da `education.json` e `research.json` in `_data/cv/`           | ✅ impaginazione, ed esami in `_data/uni-career.yml`                                                                                             |
| `_pages/teaching.md`                      | corsi da `teaching.json` in `_data/cv/`, descrizione del tutoraggio scritta qui | ✅ solo impaginazione                                                                                                                            |
| `_pages/theses.md`                        | tesi da `supervision.json` in `_data/cv/` (pagina nascosta)                     | ✅ solo impaginazione                                                                                                                            |
| `_config.yml`, immagini, resto del sito   | —                                                                               | ✅ sempre, a mano                                                                                                                                |

Per aggiungere/modificare un lavoro, un progetto, una pubblicazione, una lingua, una competenza: si fa **nel repo `Curriculum-Vitae`**, non qui. Vedi il suo README per la lista completa di "dove cambiare cosa".

## Cosa è reale e cosa è demo del tema

Pagine attive: `/projects/`, `/publications/`, `/teaching/`, `/career/`, home (`/`).
Il CV è solo il PDF: la voce "CV" del menu passa da `/cv/` (`_pages/cv.html`), che porta subito a `assets/pdf/cv_all_moderncv.pdf`. È il CV pubblico, senza numero di telefono.
Pagine disattivate (404 reale, tolte dalla navbar): blog, people, repositories, dropdown/submenus, books, news, theses — tutte contenuto demo del tema, mai usate. Il perché di ognuna, con le istruzioni esatte per riattivarla in futuro, è in [`CUSTOMIZATIONS.md`](CUSTOMIZATIONS.md) — non ripetuto qui.

## Override locali del tema

Al momento nessuno. Se un giorno copi qui un file di un gem (`_includes/`, `_layouts/`, `_sass/`) per modificarlo, registralo con:

```bash
bundle exec al-folio upgrade overrides accept --all
```

e passa il risultato per Prettier (`npx prettier --write .al-folio-overrides.yml`) prima di committare. Quel file fa da sentinella: il workflow `upgrade-check.yml` segnala, senza bloccare, se il gem cambia il file originale. Senza override il file non serve e il workflow passa lo stesso.

## Aggiornare il tema (non è un `git pull`)

Questo sito **non ha nessun legame git con `alshedivat/al-folio`** (creato con "Use this template", non un fork) — non esiste un "pull dall'upstream" da fare. In v1.x il rendering vero non vive in questo repo ma in gem Ruby pubblicati separatamente (`al_folio_core`, `al_folio_cv`, `al_folio_distill`, ecc. — elenco completo in `Gemfile`). Aggiornare il tema significa alzare il numero di versione di un gem ed eseguire `bundle update`/`bundle install` — esattamente come un pacchetto npm o pip, non un merge di file. I tuoi contenuti/config/dati non vengono mai toccati da questo processo.

Per il dettaglio su gem/ownership/confini, vedi [`docs/BOUNDARIES.md`](docs/BOUNDARIES.md) (documentazione del tema, generica ma accurata).

## Sviluppo locale

```bash
docker compose up
```

**Attenzione**: Jekyll in modalità `--watch` (quella usata da `docker compose up`) **non ricarica le modifiche a `_config.yml`** — solo il contenuto delle pagine si rigenera al volo. Se cambi `_config.yml` (es. `exclude:`, `scholar:`, qualunque impostazione), serve un riavvio vero:

```bash
docker compose down && docker compose up
```

Salvare il file e aspettare non basta.

Per una build singola (non il server con watch), utile per verificare che tutto compili prima di un push:

```bash
docker compose run --rm jekyll bundle exec jekyll build
```

## CI/CD rilevante

Il repo ha diversi workflow ereditati dal tema (CodeQL, Axe, docker image checks, ecc. — vedi `docs/` per l'elenco completo). Quelli che contano davvero per questo sito:

- **`deploy.yml`** ("Deploy site") — build Jekyll completa e pubblicazione su `gh-pages` a ogni push su `main`.
- **`prettier.yml`** ("Prettier code formatter") — controlla la formattazione di _tutto_ il repo (tranne quanto in `.prettierignore`) a ogni push/PR. Non corregge da solo: se fallisce, genera un diff scaricabile ma serve un tuo commit con la correzione (`npx prettier --write .`).
- **`upgrade-check.yml`** ("Upgrade contract checks") — l'audit del tema descritto sopra; i suoi avvisi sono sempre non bloccanti.
- **`broken-links-site.yml`** ("Check for broken links on site") — controllo reale dei link nel sito buildato, gira dopo ogni deploy riuscito.
- **`update-citations.yml`** ("Update Google Scholar Citations") — aggiorna `_data/citations.yml` da Google Scholar, 3 volte a settimana.

**Nota**: c'è anche un `broken-links.yml` (nome quasi identico al primo) che risulta **sempre "skipped"** nella tab Actions — non è un errore, è un file `if: github.repository == 'alshedivat/al-folio'` residuo del tema originale, disattivato per sempre su questo fork. Il controllo vero è `broken-links-site.yml`, sopra. Se lo vedi sempre skippato, è normale, ignoralo.

I push da `Curriculum-Vitae` arrivano qui già come commit pronti (non c'è un workflow _in questo repo_ che li "riceve" attivamente — è la CI dell'altro repo che fa il checkout di questo e pusha).

## Attenzione a questo (bug reali già risolti)

- **Mai un esempio BibTeX commentato con `%` dentro `_bibliography/papers.bib`**, per quanto sembri innocuo — verificato che fa crashare la build con le versioni attuali del toolchain (`jekyll-scholar`/`bibtex-ruby`). Il generatore nel repo CV non ne produce più; se editi quel file a mano, evita questo pattern. Dettagli completi in `CUSTOMIZATIONS.md` → sezione Publications, punto 7.
- **Non usare azioni GitHub tipo `cpina/github-action-push-to-another-repository`** per push cross-repo verso questo sito — fanno `rm -rf` sulla cartella target prima di copiare, e hanno cancellato per errore diversi file reali in passato. Il pattern sicuro (checkout diretto + `git add` mirato) è quello già in uso nella CI del repo CV.

## Per approfondire

- [`CUSTOMIZATIONS.md`](CUSTOMIZATIONS.md) — log dettagliato di ogni funzionalità del tema disattivata/riattivata, con motivo e istruzioni di rollback.
- README del repo `Curriculum-Vitae` (privato) — dove e come modificare i dati veri (CV, progetti, pubblicazioni).
- [`docs/README.md`](docs/README.md), [`docs/QUICKSTART.md`](docs/QUICKSTART.md), [`docs/INSTALL.md`](docs/INSTALL.md), [`docs/CUSTOMIZE.md`](docs/CUSTOMIZE.md), [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md), [`docs/FAQ.md`](docs/FAQ.md) — documentazione generica del tema al-folio, utile per capacità non specifiche di questo sito.
- [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) / [`.github/copilot-instructions.md`](.github/copilot-instructions.md) — regole per assistenti AI che lavorano su questo repo (es. quando serve l'audit degli override) — utile leggerli prima di far lavorare un agente qui.
