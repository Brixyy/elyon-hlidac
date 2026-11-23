# Hlídání Elyonu

Každých 15 minut GitHub Actions zvenku ověří `https://api.elyon.dev/ready`. Při výpadku (dva neúspěšné pokusy po sobě) založí issue se štítkem `vypadek` a pošle jednu zprávu do Telegramu; po obnovení issue zavře a pošle druhou. Bez AI, zdarma (veřejné repo).

Tajemství: `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID`. Zkušební zpráva: Actions › Hlídání serveru Elyonu › Run workflow › zkouška.
