"""Pošle zprávu hlídače do Telegramu jako bohatou zprávu (sendRichMessage) z předgenerované složky zpravy/<druh>/.

  python3 scripts/posli_zpravu.py <druh> [KLIC=hodnota ...] --zaloha "prostý text"

Hodnoty se HTML-escapují a dosadí za {{KLIC}} v zprava.html. Když bohatá zpráva selže (cokoli kromě HTTP 200 a ok),
pošle se prostý text z --zaloha, ať se výpadek neztratí. Token a chat z prostředí TG_TOKEN a TG_CHAT, nevypisují se.
"""
import html
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request
import uuid

API = "https://api.telegram.org/bot%s/%s"


def volej(metoda, telo, hlavicky):
    try:
        pozadavek = urllib.request.Request(API % (os.environ["TG_TOKEN"], metoda), data=telo, headers=hlavicky)
        with urllib.request.urlopen(pozadavek, timeout=30) as odpoved:
            return json.load(odpoved).get("ok") is True
    except Exception as chyba:  # token je v adrese, proto se chyba nevypisuje celá
        print("Telegram %s: %s" % (metoda, type(chyba).__name__))
        return False


def bohata(druh, hodnoty):
    slozka = pathlib.Path(__file__).resolve().parent.parent / "zpravy" / druh
    spec = json.loads((slozka / "zprava.json").read_text(encoding="utf-8"))
    obsah = (slozka / "zprava.html").read_text(encoding="utf-8")
    for klic, hodnota in hodnoty.items():
        obsah = obsah.replace("{{%s}}" % klic, html.escape(hodnota))
    if "{{" in obsah:
        return False
    obrazky = re.findall(r'tg://photo\?id=(\w+)', obsah)
    pole = {"chat_id": os.environ["TG_CHAT"], "rich_message": json.dumps(
        {"html": obsah, "media": [{"id": o, "media": {"type": "photo", "media": "attach://f%d" % i}} for i, o in enumerate(obrazky)]},
        ensure_ascii=False)}
    if spec.get("detail"):
        pole["reply_markup"] = json.dumps({"inline_keyboard": [[{"text": spec.get("detail_text") or "Detail",
                                                                  "web_app": {"url": spec["detail"]}}]]}, ensure_ascii=False)
    hranice = uuid.uuid4().hex
    telo = b""
    for klic, hodnota in pole.items():
        telo += ('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n' % (hranice, klic)).encode() + hodnota.encode("utf-8") + b"\r\n"
    for i, o in enumerate(obrazky):
        telo += ('--%s\r\nContent-Disposition: form-data; name="f%d"; filename="f%d.png"\r\nContent-Type: image/png\r\n\r\n'
                 % (hranice, i, i)).encode() + (slozka / (o + ".png")).read_bytes() + b"\r\n"
    telo += ("--%s--\r\n" % hranice).encode()
    return volej("sendRichMessage", telo, {"Content-Type": "multipart/form-data; boundary=" + hranice})


def main(argv):
    if "--zaloha" not in argv or len(argv) < 3 or argv.index("--zaloha") != len(argv) - 2:
        sys.exit(__doc__)
    druh, *rest = argv[:-2]
    hodnoty = dict(a.split("=", 1) for a in rest)
    zaloha = argv[-1]
    try:
        hotovo = bohata(druh, hodnoty)
    except Exception as chyba:
        print("Bohatá zpráva: %s" % type(chyba).__name__)
        hotovo = False
    if hotovo:
        print("Telegram: bohatá zpráva odeslána")
        return 0
    telo = urllib.parse.urlencode({"chat_id": os.environ["TG_CHAT"], "text": zaloha}).encode()
    if volej("sendMessage", telo, {}):
        print("Telegram: odeslán prostý text (záloha)")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
