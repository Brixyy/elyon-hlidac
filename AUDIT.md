# Audit elyon-hlidac
Projektová část skillu `audit` (agent-kit). Pravidla projektu jsou v `AGENTS.md`.

## Kdy a kam
- Kdy: Loop „Audit – celý projekt“, termín v exportu `portfolio/loops.json` (Brixyy/asistent); mimořádně na požádání
- Rozsah: lehký (oblasti 1, 3, 5, 9, 10) + provoz z historie běhů GitHub Actions
- Zpráva: souhrnné issue „Audit projektu RRRR-MM-DD“ se štítkem `audit-projektu` v Brixyy/elyon-hlidac (jiné místo není)
- Předchozí audit: poslední issue se štítkem `audit-projektu`
- Upozornění uživateli při běhu Loopem: Telegram bot asistenta (skill `telegram-zprava`)

## Přístupy (jen čtení)
- Kód: `main`, kontroly ve worktree na pevném commitu
- Produkce: `gh run list` / `gh run view` pro `hlidani.yml`, `zachrana.yml`, `potvrzeni.yml`; `gh issue list` (záznamy „Výpadek …“); `gh secret list` (jen názvy); `curl https://api.elyon.dev/ready`
- Healthchecks.io: bez přístupu (neověřeno)
- Ruční běhy workflow audit nespouští (viz `AGENTS.md`, Trvalé souhlasy)

## Měřítka projektu
- Mezery v řetězu (rozdíl konce článku a startu dalšího) a běhy s chybou za období
- Počet záznamů „Výpadek“ a kolik z nich byl planý poplach
- Rozpoznané slepé runnery (běhy „Potvrzení …“ s aspoň jedním úspěchem)
- Doba od začátku výpadku do zprávy (cíl do 20 min)

## Otázky projektu
- Plní se scénáře 1–7 z `CIL.md`? Hlásí se každý skutečný výpadek a nic navíc?

## Kontroly kódu
- `bash -n scripts/kontrola.sh`, `python -I -m py_compile scripts/*.py`, `shellcheck`, `actionlint`
