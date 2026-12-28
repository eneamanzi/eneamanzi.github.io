# TODO

Cose da fare su questo sito. Quelle che riguardano i dati e i PDF sono nel `TODO.md` del repo `Curriculum-Vitae`.

- [ ] **Rivedere i testi delle pagine dei progetti**, `_projects/apiguard-assurance.md` e `_projects/event-driven-iot-kafka-kong.md`: sono bozze del 2026-12-28, online ma non ancora approvate. La struttura delle pagine è in `CUSTOMIZATIONS.md`, sezione "Projects".
- [ ] **Se la pubblicazione è di nuovo lenta, evitare di scaricare ImageMagick ogni volta.** Il 2026-12-23 il passo "Install and Build" di `deploy.yml` è durato quasi 8 minuti invece di circa uno: oltre 6 sono serviti a scaricare ImageMagick, perché il server dei pacchetti Ubuntu era lento. Se non ricapita, cancellare questa voce.
- [ ] **Più avanti, news nella home**: ora spente. Come riattivarle e scriverle è in `CUSTOMIZATIONS.md`, sezione "News".
- [ ] **Più avanti, pagina Theses**: pronta ma nascosta. Come attivarla è in `CUSTOMIZATIONS.md`, sezione "Theses".
- [ ] **Più avanti, paper in evidenza nella home**: quando ce ne sono alcuni, `selected_papers: true` in `_pages/about.md` e `selected = {true}` nei `.bib` scelti, nel repo `Curriculum-Vitae`.
- [ ] **Passare i workflow a Ruby 3.4 entro il 31 marzo 2027**, quando finisce il supporto di Ruby 3.3 (ora usano `ruby-version: "3.3"`). Farlo quando passa anche al-folio, o dopo una build di prova riuscita.
