# Koordinace elyon-hlidac
Projektová část skillu `koordinator`; pravidla projektu jsou v `AGENTS.md`.
- Zásobník: GitHub Issues se štítkem `k práci`; přednost má ticket od kritika a vše, co ohrožuje scénáře v `CIL.md`. Strop souběhu: Local 1, Cloud 2 (skoro všechna práce mění `.github/workflows/hlidani.yml`, takové úkoly jdou po jednom). Issue „Výpadek <čas> UTC“ zakládá a zavírá hlídač sám (zámek proti opakovanému hlášení): netřídit jako práci, ručně nezavírat.
- Hranice: nastavení repa, tajemství (Telegram, Healthchecks) a mazání štítků či issue jen po souhlasu uživatele. Práce, která potřebuje klíče nebo `ssh vps`, běží na PC, ostatní v cloudu.
- Ověření a nasazení: produkce je `main`; čekající článek řetězu má verzi z doby, kdy vznikl, takže změna `hlidani.yml` platí bez zásahu až po doběhnutí běžícího i čekajícího článku (až ~11 h 30 min; dřív jen ručním spuštěním řetězu na `main`, které čekající článek nahradí, a to po souhlasu uživatele). `zachrana.yml` a `potvrzeni.yml` se berou z `main` při dalším spuštění. Po sloučení ověř: řetěz má běžící a čekající běh (`gh run list -w hlidani.yml`, u nového kódu sedí `headSha`), záchrana prošla.
- Pasti:
  - Ruční běh `hlidani.yml` (i na větvi) vstoupí do skupiny `hlidani-retez` a nahradí čekající článek; zkoušej jen se `zkouska: true` (pošle skutečnou zprávu do Telegramu uživatele, jen cíleně), nebo vůbec.
  - Nový workflow jde ručně spustit až po sloučení do `main`; logiku kroků zkoušej lokálně s náhradami `gh` a `curl`.
  - Prázdný commit „Udržení plánu hlídání“ je záměrný push hlídače přímo do `main` (viz `AGENTS.md`): nevracej ho a nezapínej ochranu větve `main`, která by ho zablokovala.
  - CI na PR je jen `kontrola.yml` (syntaxe a chování `scripts/kontrola.sh`); brána PR je zelená kontrola, místní ověření logiky workflow a review.
- Denně: nic.
