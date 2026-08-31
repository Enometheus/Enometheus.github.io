# -*- coding: utf-8 -*-
"""index.html + medya -> _artifact.html (tek dosya, data URI gomulu).

itch.io icin index.html + yanindaki dosyalar zipnenir; Artifact icin bu tek dosya.
"""
import base64
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".mp4": "video/mp4"}


def data_uri(name):
    path = os.path.join(HERE, name)
    ext = os.path.splitext(name)[1].lower()
    with open(path, "rb") as fh:
        blob = base64.b64encode(fh.read()).decode("ascii")
    return "data:%s;base64,%s" % (MIME[ext], blob)


def main():
    html = io.open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

    # src="something.jpg" / poster="..." / src="....mp4" -> gomulu data URI
    def swap(m):
        attr, name = m.group(1), m.group(2)
        return '%s="%s"' % (attr, data_uri(name))

    html = re.sub(r'\b(src|poster)="([^"/:]+\.(?:jpg|jpeg|png|mp4))"', swap, html)

    out = os.path.join(HERE, "_artifact.html")
    io.open(out, "w", encoding="utf-8").write(html)
    size = os.path.getsize(out)
    print("_artifact.html: %.2f MB" % (size / 1048576.0))
    left = re.findall(r'\b(?:src|poster)="([^"]*\.(?:jpg|jpeg|png|mp4))"', html)
    print("gomulmeyen kalan:", left if left else "yok")


if __name__ == "__main__":
    main()
