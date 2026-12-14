# Cíl elyon-hlidac
Mění jen uživatel; agenti podle něj měří rozhodnutí a rozpor hlásí, nemění.

## Cíl
Když server Elyonu přestane odpovídat nebo odpovídá vnitřní chybou, dozvíš se to do Telegramu, i když máš počítač vypnutý.

## Pro koho
Pro tebe jako provozovatele Elyonu, který obchoduje se skutečnými penězi a nemůže server hlídat sám.

## Úspěch poznáme podle
- Každý výpadek nebo vnitřní chyba serveru delší než 15 minut se ohlásí do Telegramu nejpozději do 20 minut od začátku.
- Hlídání nestojí déle než 1 hodinu v kuse, ani když GitHub vynechá plánované běhy.
- Provoz stojí 0 Kč a nepotřebuje AI ani tvůj počítač.

## Hotovo = scénáře
1. Server Elyonu přestane odpovídat nebo odpovídá vnitřní chybou → do 20 minut přijde do Telegramu karta „Výpadek“ s tlačítkem Detail a na GitHubu vznikne záznam výpadku.
2. Server se zase rozběhne → přijde karta „Obnoveno“ a záznam výpadku se sám zavře.
3. Spustím na GitHubu ruční zkoušku → do Telegramu přijde zkušební zpráva.
4. Řetěz hlídání se přetrhne → záchrana ho sama znovu spustí a dá mi vědět do Telegramu.
5. Nikdo na projekt dva měsíce nesáhne → hlídání běží dál bez zásahu.
6. Otevřu hub → na mapě projektu vidím, jestli hlídání a záchrana právě běží.
7. Hlídač sám přestane běžet (i když GitHub Actions v repu zastaví) → do hodiny se ozve pojistka mimo GitHub.

## Co cílem není
- Server neopravuje ani na něm nic nemění, jen se zvenku ptá.
- Nehlídá obchody a peníze; to dělají pojistky přímo v Elyonu.
- Nezachytí krátký výpadek mezi dvěma kontrolami.
- Neměří rychlost serveru ani nevede statistiky.

## Mantinely
- Bez AI a zdarma: veřejné repo a běžné stroje GitHubu; mimo GitHub jen bezplatná pojistka Healthchecks.io, která hlídá hlídač.
- Nezávislé na plánovači GitHubu i na tvém počítači.
- Tajemství jsou jen dvě pro Telegram a adresa pojistky.
- Zprávy do Telegramu jen jako karta, bez odkazů na GitHub.

Zdroj: README.md, hub/jak-funguje.json, .github/workflows (hlidani.yml, zachrana.yml), Brixyy/elyon#2161, Brixyy/elyon-hlidac#10, #13, #15, #16, pravidlo Telegramu (Brixyy/asistent#485)
Schváleno uživatelem: 2026-12-08
Doplněno odpověďmi uživatele na otázky k cíli: 2026-12-10 (Brixyy/agent-kit#236).
Pojistka mimo GitHub schválena uživatelem: 2026-12-14 (Brixyy/elyon-hlidac#30).
