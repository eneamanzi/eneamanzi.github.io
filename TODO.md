# TODO

Cose da fare su questo sito. Quelle che riguardano i dati e i PDF sono nel `TODO.md` del repo `Curriculum-Vitae`.

- [ ] **Se la pubblicazione è di nuovo lenta, evitare di scaricare ImageMagick ogni volta.** Il 2026-12-23 il passo "Install and Build" di `deploy.yml` è durato quasi 8 minuti invece di circa uno: oltre 6 sono serviti a scaricare ImageMagick, perché il server dei pacchetti Ubuntu era lento. Se non ricapita, cancellare questa voce.
- [ ] **Nomi delle lauree**: allinearli a `data/20-education.json` del repo `Curriculum-Vitae`. Restano "Cyber Security" e "System and Network Security" in `_data/uni-career.yml`, e "Cyber Security" nella descrizione in `_config.yml`.
- [ ] **Rivedere la home** e togliere i resti del tema (pagine di esempio, immagini, pagina dei plugin).
- [ ] **Passare i workflow a Ruby 3.4 entro il 31 marzo 2027**, quando finisce il supporto di Ruby 3.3 (ora usano `ruby-version: "3.3"`). Farlo quando passa anche al-folio, o dopo una build di prova riuscita.
- [ ] **Controllare l'ORCID** dopo il prossimo push di `Curriculum-Vitae`: l'icona deve comparire tra i contatti della home e aprire https://orcid.org/0009-0008-9490-1382. Arriva da `data/10-personal.json`, non va scritto qui.
