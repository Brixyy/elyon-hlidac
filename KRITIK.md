# Kritik elyon-hlidac
Projektová část skillu `kritik` (agent-kit). Cíl projektu je v `CIL.md` (mění jen uživatel), pravidla v `AGENTS.md`. Kritik jen čte: tento soubor ani `CIL.md` nemění.

## Rytmus
- Denní dohled: ne (projekt je malý a stabilní; zapnout může jen uživatel).
- Týdenní pohled: v noci na pondělí (přesný čas v exportu `portfolio/loops.json` asistenta).

## Kam
- Deník: Diskuze „Deník kritika“ (https://github.com/Brixyy/elyon-hlidac/discussions/34, kategorie General). Týdenní pohled je nový komentář.
- Telegram: bot asistenta (rozhodovací tlačítka umí jen on; skill `telegram-zprava`); tlačítko Detail bez odkazu na GitHub, nebo bez tlačítka.
- Návrhy zařazovat: jen štítky kritika (`kritik` + `čeká na uživatele`).
- Strop otevřených issues: **10**; nad ním technické tickety jen při chybě ohrožující provoz, data nebo spotřebu AI.
- Doplnění znalostí navrhovat do: `README.md` (a mapa `hub/jak-funguje.json`).

## Oblasti semaforu
- **Směr:** soulad s `CIL.md` (zdarma, bez AI, nezávislé na plánovači GitHubu a na počítači uživatele; nic navíc).
- **Výsledky:** hlásí se každý skutečný výpadek do 20 minut a nic navíc (scénáře 1–7 z `CIL.md`).
- **Peníze a data:** zdarma (veřejné repo, standardní runner, bezplatná pojistka); žádná data zákazníků.
- **Bezpečnost:** jen tři tajemství (`TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID`, `HEALTHCHECKS_PING_URL`), v historii žádné tokeny, oprávnění workflow co nejmenší.
- **Provoz:** řetěz bez mezer, záchrana, plané poplachy, pojistka Healthchecks.

## Měřítka do týdenní tabulky
Cíl je v `CIL.md`; kritik prahy nemění ani neodhaduje. Co nejde přečíst, je „—“.
- Mezery v řetězu a běhy s chybou za týden – `gh run list -R Brixyy/elyon-hlidac --workflow hlidani.yml -L 50 --json status,conclusion,createdAt,updatedAt`.
- Záznamy „Výpadek“ za týden a kolik z nich byl planý poplach – `gh issue list -R Brixyy/elyon-hlidac --state all --search "Výpadek in:title"`.
- Slepé runnery rozpoznané potvrzením (běhy `potvrzeni.yml` s aspoň jedním úspěchem) – `gh run list --workflow potvrzeni.yml`, výsledek z úloh: `gh run view <id> --json jobs` (samotný běh je zelený i při výpadku, #53).
- Nouzová spuštění záchrany za týden – `gh run list --workflow zachrana.yml` (běhy, jejichž log obsahuje „Aktivních běhů řetězu: 0“).
- Otevřené issues proti stropu 10 – `gh issue list --state open`.
- Server teď odpovídá – `curl -s -o /dev/null -w "%{http_code}" https://api.elyon.dev/ready`.

## Denní otázky projektu
- (Denní dohled je vypnutý.)

## S kým se srovnávat
- Hlídání dostupnosti služeb zdarma: Healthchecks.io, UptimeRobot, Better Stack, GitHub Actions jako hlídač (zdroj s datem vždy uvede kritik, jména z hlavy nepoužívá).

## Témata týdenního pohledu (v pořadí, 1–2 týdně)
1. Spolehlivost řetězu: mezery, slepé runnery, limity GitHub Actions ve veřejném repu.
2. Doručení zpráv: co se stane, když Telegram nebo síť runneru selže.
3. Pojistka mimo GitHub: ověřený ostrý poplach, ne jen zkušební zpráva.
4. Rychlost hlášení: doba od začátku výpadku do zprávy proti 20 minutám.

## Kritéria hodnocení výstupů
- Zprávy do Telegramu: karta bez odkazů na GitHub, jasně řekne, co se děje a co udělat; skóre 0–10.
- Čísla v týdenní tabulce musí souhlasit se zdrojem; nic vymyšleného.

## Přístupy (jen čtení)
- Kód a issues: `Brixyy/elyon-hlidac`, hlavní větev `main`; rozhodnutí v `CIL.md` a `README.md`.
- Produkce: `gh run list` / `gh run view`, `gh issue list`, `curl https://api.elyon.dev/ready`.
- Nečíst: `.env*`, tajemství a tokeny, Healthchecks.io (bez přístupu), server Elyonu.
