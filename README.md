# Glass System Utility – Warder Evolution

## Aktuálne podpísané vydanie

**0.41.49** · [Podpísaný prírastkový kanál](plugin/update/runtime/manifest.json). Výsledok kontroly sa zobrazuje priamo v GSU; centrum projektov odlišuje nainštalovaný a stabilný IPK od runtime aktualizácií. Merací engine nezmenený.

## Stabilný inštalačný IPK

**0.41.48** · [GitHub vydanie](https://github.com/Evolution-by-Warder/GSU-Warder-Evolution/releases/tag/v0.41.48) · [Stiahnuť IPK](https://github.com/Evolution-by-Warder/GSU-Warder-Evolution/releases/download/v0.41.48/enigma2-plugin-extensions-gsu_0.41.48_all.ipk).

## Čo plugin dokáže

Glass System Utility (GSU) je súprava diagnostických a servisných nástrojov pre Enigma2. Pomôže ti zistiť, či výpadky alebo pomalá odozva súvisia so signálom, sieťou, úložiskom alebo stavom prijímača.

- **Signál, tunery a ladenie** | Pri výpadkoch obrazu si môžeš pozrieť priebeh SNR, AGC, BER a zámku signálu. Na samostatných obrazovkách nájdeš údaje o transpondéri, tuneroch a službe. Hodnoty v dB alebo meranie dátového toku závisia od podpory na prijímači.
- **Sieť a Warder Speed Test** | Skontroluješ IP adresu, DNS, bránu alebo odozvu pripojenia. Warder Speed Test meria sťahovanie, odosielanie, ping a jitter priamo na prijímači. Merací server môžeš nechať vybrať automaticky alebo ho zvoliť ručne a k výsledkom sa môžeš vrátiť v histórii.
- **Stav systému a servis** | Sleduješ využitie procesora, pamäte, flash, diskov a dostupné údaje o teplote. Pri nedostatku miesta zistíš, čo zaberajú picony, skiny, EPG či logy. V servisných nástrojoch môžeš pozrieť logy, stav podporovaných služieb CAM/ECM alebo si prečítať diagnostický report pred uložením.

<details>
<summary>English</summary>

Glass System Utility (GSU) is a set of diagnostic and service tools for Enigma2. It helps you work out whether interruptions or slow response might be related to signal, network, storage or receiver resources.

- **Signal, tuners and tuning** | When the picture breaks up, check the history of SNR, AGC, BER and signal lock. Separate screens show transponder, tuner and service data. Readings in dB and bitrate measurement depend on receiver support.
- **Network and Warder Speed Test** | Check the IP address, DNS, gateway or connection response time. Warder Speed Test measures download, upload, ping and jitter on the receiver. Let it choose a test server automatically or select one yourself, and revisit results in the history.
- **System health and service tools** | Monitor CPU, memory, flash, disks and available temperature readings. If space is tight, see what is used by picons, skins, EPG data and logs. Service tools let you inspect logs, check supported CAM/ECM services or review a diagnostic report before saving it.

</details>

<details>
<summary>Deutsch</summary>

Glass System Utility (GSU) bündelt Diagnose- und Servicewerkzeuge für Enigma2. Damit kannst du prüfen, ob Unterbrechungen oder langsame Reaktionen mit Signal, Netzwerk, Speicher oder dem Receiver zusammenhängen.

- **Signal, Tuner und Suchlauf** | Bei Bildaussetzern siehst du den Verlauf von SNR, AGC, BER und Signallock. Eigene Ansichten zeigen Transponder-, Tuner- und Dienstdaten. Werte in dB und Bitratenmessung hängen von der Unterstützung des Receivers ab.
- **Netzwerk und Warder Speed Test** | Prüfe IP-Adresse, DNS, Gateway oder Reaktionszeit der Verbindung. Warder Speed Test misst Download, Upload, Ping und Jitter direkt auf dem Receiver. Wähle den Testserver automatisch oder manuell und rufe frühere Ergebnisse im Verlauf ab.
- **Systemzustand und Service** | Behalte CPU, Arbeitsspeicher, Flash, Laufwerke und verfügbare Temperaturwerte im Blick. Bei Platzmangel siehst du, wie viel Picons, Skins, EPG und Protokolle belegen. Im Servicebereich kannst du Protokolle und unterstützte CAM/ECM-Dienste prüfen oder einen Diagnosebericht vor dem Speichern lesen.

</details>

<details>
<summary>Русский</summary>

Glass System Utility (GSU) — набор диагностических и сервисных инструментов Enigma2. Он помогает проверить, связаны ли сбои или медленный отклик с сигналом, сетью, накопителем или ресурсами ресивера.

- **Сигнал, тюнеры и поиск каналов** | При сбоях изображения можно посмотреть историю SNR, AGC, BER и захвата сигнала. Отдельные экраны показывают данные транспондера, тюнера и сервиса. Значения в дБ и измерение битрейта зависят от поддержки ресивера.
- **Сеть и Warder Speed Test** | Проверь IP-адрес, DNS, шлюз или время отклика соединения. Warder Speed Test измеряет загрузку, отдачу, пинг и джиттер на ресивере. Тестовый сервер выбирается автоматически или вручную, а результаты доступны в истории.
- **Состояние системы и обслуживание** | Следи за процессором, памятью, флеш-памятью, дисками и доступными показаниями температуры. Если места мало, проверь объём пиконов, скинов, данных EPG и журналов. Сервисные инструменты позволяют просмотреть журналы, проверить поддерживаемые службы CAM/ECM и прочитать диагностический отчёт перед сохранением.

</details>

[Produktová stránka, galéria a návody](https://warder-evolution.eu/gsu.html)

## Inštalácia a aktualizácia

Pri novej inštalácii použite [aktuálny IPK](https://github.com/Evolution-by-Warder/GSU-Warder-Evolution/releases/download/v0.41.48/enigma2-plugin-extensions-gsu_0.41.48_all.ipk) a správcu lokálnych balíkov. Pri existujúcej inštalácii použite zabudovaný aktualizátor GSU; aktuálna podpísaná prírastková aktualizácia 0.41.49 nadväzuje na základný IPK 0.41.48. Pri veľmi starých verziách už historické automatické migračné mosty r93/r6 nie sú dostupné. Zálohujte nastavenia a použite ručne aktuálny podpísaný IPK 0.41.48 v správcovi balíkov; pri nekompatibilnej starej identite nepoužívajte vynútenú inštaláciu. Pozri [historický migračný záznam](docs/PACKAGE-GROUP-MIGRATION.md). Inštalačný adresár `Plugins/Extensions/GlassSysUtil` zostáva zachovaný.

Aktualizátor overuje veľkosť, SHA256 a obsah balíka pred inštaláciou. Automatická aj ručná ponuka používa preložené potvrdenie **Nie / Áno**. Výsledok ručnej kontroly vrátane chyby sa zobrazuje priamo v príslušnom okne GSU; nová verzia vyžaduje potvrdenie.

## Jazyky a kompatibilita

Rozhranie sleduje jazyk prijímača. Aktuálne vydávacie poznámky používajú 20 jazykov vrátane RU; základný IPK zachováva aj samostatný historický UI katalóg `uk`. Dni, mesiace, aktualizácie a texty diagnostických centier; pôvodné preklady a anglický fallback sú zachované. [Rozsah lokalizácie](plugin/LOCALIZATION.md).

Vývojové kontroly používajú Python 3.14.7; používateľské overenie prebehlo na OpenATV 8. Nie je tým potvrdená funkčnosť na každom modeli a image ani nepoužívané CCcam/Mbox/samostatné SRV služby.

## Vývoj

Jediné aktívne jadro je v [`plugin/`](plugin/). `main` obsahuje aktuálny projekt, `original-python314` je vydávacia vetva. Jej názov a interný identifikátor feedu zostávajú kvôli kompatibilite; vydania sú stabilné.

```sh
python3 -m unittest discover -s plugin/tests -q
python3 plugin/tools/build_ipk.py
```

Chránený systém vydávania Trezor overuje a podpisuje produkčný balík a aktualizačné manifesty. Staré kanály sú zachované iba ako historické technické adresy; ich pôvodné migračné IPK už nie sú dostupné. Aktuálny moderný základ je 0.41.48. [Postup vydávania](docs/VYDAVANIE.md).

## Autorstvo

Projekt vychádza z Glass System Utility 13.20. Pôvodné autorstvo a potrebné pôvodné zdroje zostávajú zachované; Warder Evolution označuje pokračovanie, údržbu a úpravy. Výrobné grafické podklady sú v `plugin/artwork/` a do prijímača sa neinštalujú.

## Zaradenie v správcovi pluginov — 30. október 2026

**Historické zaradenie v správcovi balíkov → Balíčky s rozšíreniami → gsu-warder-evolution**. Vtedajší inštalačný súbor: `enigma2-plugin-extensions-gsu_0.41.5_all.ipk`. Historický prechod cez r93 a 13.41-r6 bol vyradený z distribúcie; veľmi staré inštalácie dnes používajú ručne aktuálny podpísaný IPK 0.41.48. [Prechod, zachovanie nastavení a overenie](docs/PACKAGE-GROUP-MIGRATION.md). [Kontrola všetkých troch skupín](docs/PLUGIN-PACKAGE-GROUPS.json).
