"""Přegeneruje obrázky a HTML zpráv hlídače ze zpravy/*/zprava.json.

Vzhled kreslí skript asistenta (Brixyy/asistent, nastroje/telegram_zprava.py), který do tohoto repa nepatří
(obsahuje výchozí ID chatu). Potřebuje Chrome nebo Edge.

  python -I scripts/generovat_zpravy.py <cesta k telegram_zprava.py>
"""
import pathlib
import subprocess
import sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
vzhled = pathlib.Path(sys.argv[1]).resolve()
for spec in sorted((pathlib.Path(__file__).resolve().parent.parent / "zpravy").glob("*/zprava.json")):
    slozka = spec.parent
    for stary in [*slozka.glob("zahlavi.png"), *slozka.glob("sekce*.png")]:
        stary.unlink()
    subprocess.run([sys.executable, "-I", str(vzhled), "nahled", str(spec), str(slozka)], check=True, stdout=subprocess.DEVNULL)
    print("ok", slozka)
