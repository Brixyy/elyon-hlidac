# Koordinace elyon-hlidac
Projektová část skillu `koordinator`; pravidla projektu jsou v `AGENTS.md`.
- Zásobník: GitHub Issues se štítkem `k práci`; přednost má ticket od kritika a vše, co ohrožuje scénáře v `CIL.md`. Strop souběhu: 2 vlákna (skoro všechna práce mění `.github/workflows/hlidani.yml`, takové úkoly jdou po jednom).
- Hranice: nastavení repa, tajemství (Telegram, Healthchecks) a mazání štítků či issue jen po souhlasu uživatele.
- Ověření a nasazení: produkce je `main`; změna workflow platí od dalšího článku řetězu (do 5 h 45 min) nebo hned u plánované záchrany. Po sloučení ověř: řetěz má běžící a čekající běh (`gh run list -w hlidani.yml`), záchrana prošla, nový workflow spusť ručně na `main`.
- Pasti:
  - Ruční běh `hlidani.yml` (i na větvi) vstoupí do skupiny `hlidani-retez` a nahradí čekající článek; zkoušej jen se `zkouska: true`, nebo vůbec.
  - Nový workflow jde ručně spustit až po sloučení do `main`; logiku kroků zkoušej lokálně s náhradami `gh` a `curl`.
  - V repu není CI; brána PR je lokální kontrola a review.
- Denně: nic.
