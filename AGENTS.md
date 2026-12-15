# Hlídání Elyonu: pravidla pro agenty

Jak hlídání funguje, je v `README.md`.
Cíl projektu je v `CIL.md` (mění jen uživatel; agenti podle něj měří rozhodnutí a rozpor hlásí).

## Struktura
- Mapa projektu pro hub je `hub/jak-funguje.json` (návod Brixyy/hub `docs/mapa-projektu.md`); při změně architektury ji uprav ve stejném PR.

## Trvalé souhlasy
- Ověřovací běhy, které nic nemění a nic neposílají do Telegramu (třeba ruční `potvrzeni.yml`), spouštěj sám bez ptaní (uživatel 15. 12. 2026). Neplatí pro `hlidani.yml`: ruční běh nahradí čekající článek řetězu a `zkouska` posílá zprávu do Telegramu.
