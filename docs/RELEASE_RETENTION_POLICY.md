# GSU Warder Evolution — retencia vydaní (30.12.2026)

**Záväzné pravidlo vlastníka:** ponechať aktuálne ostré inštalačné vydanie a maximálne dve predchádzajúce. Samostatne spravovať podpísané runtime manifesty a ich potrebné objekty. Nová prírastková verzia nevytvára nový IPK ani samostatný GitHub Release.

## Aktuálne zachované IPK

- `v0.41.48` — aktuálny stabilný základ, `plugin/update/stable-modern.json`
- `v0.41.46`
- `v0.41.45`

Aktuálny podpísaný runtime: **0.41.49**, generácia 3. Nebola zmenená stabilná distribúcia IPK. Historické migračné mosty r93 a r6 boli vyradené z distribúcie; veľmi staré inštalácie používajú ručne aktuálny podpísaný IPK po zálohe nastavení. Staršia dokumentácia o štyroch Releases a migračných výnimkách je historická a neplatí pre aktuálnu čistiacu politiku.

Spoločný chránený systém Trezor riadi publikovanie; starý samostatný plánovač retencie je historický, nesmie prepisovať aktuálne centrálne pravidlo. Neodstraňovať aktuálne feedy, objekty potrebné pre platné runtime manifesty, zdrojový kód, nastavenia ani používateľské údaje. Historické Git commity a tagy sa neprepisujú. Zachovať `main` a aktívnu vydávaciu vetvu `original-python314`. Funkčný `plugin/resources.tar.gz` nie je starý inštalačný balík.
