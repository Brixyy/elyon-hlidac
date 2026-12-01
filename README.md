# Hlídání Elyonu

GitHub Actions zvenku každých 15 minut ověří `https://api.elyon.dev/ready`. Při výpadku (dva neúspěšné pokusy po sobě) založí issue se štítkem `vypadek` a pošle jednu zprávu do Telegramu; po obnovení issue zavře a pošle druhou. Bez AI, zdarma (veřejné repo, standardní runner).

**Nezávisle na plánovači GitHubu** (Brixyy/elyon#2161): `hlidani.yml` je samoobnovovací řetěz. Každý běh hned na začátku spustí další (`workflow_dispatch` s `GITHUB_TOKEN`), ten čeká ve frontě skupiny souběžnosti `hlidani-retez` a naváže, až současný běh skončí. Jeden běh dělá 24 kontrol po 15 minutách (5 h 45 min, limit jobu je 6 h). Když se další běh nespustí ani na třetí pokus, přijde zpráva do Telegramu. `zachrana.yml` (plánovaný, `7,37 * * * *` a denně) řetěz znovu spustí, když nemá žádný běžící ani čekající běh. Řetěz jednou za 30 dní udělá prázdný commit, aby GitHub plán záchrany nevypnul.

Tajemství: `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID`. Zkušební zpráva: Actions › Hlídání serveru Elyonu › Run workflow › zkouška. Ruční start řetězu: Run workflow bez zkoušky s výchozími hodnotami (nový běh nahradí čekající článek, řetěz zůstane jeden). Ruční běh s vypnutým „Spustit další článek“ řetěz po svém konci zastaví; obnoví ho až záchrana.
