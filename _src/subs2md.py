"""Convertit un texte de sous-titres (une phrase par ligne) en récit _src/*.md."""
import re

def convert(path, chapters, drop=(), replace=None, images=None, intro_end=None, maxw=55):
    replace = replace or {}; images = images or {}
    lines = [(i + 1, l.strip()) for i, l in enumerate(open(path, encoding="utf-8").read().split("\n"))]
    out, para, words = [], [], 0

    def flush():
        nonlocal para, words
        if para:
            t = " ".join(para)
            t = re.sub(r"…\s+([a-zà-ÿ])", r"… \1", t)
            out.append(t)
        para, words = [], 0

    out.append("## intro")
    for n, l in lines:
        if not l:
            continue
        if n in chapters:
            flush(); out.append("## " + chapters[n])
        if n in drop:
            continue
        l = replace.get(n, l)
        if l:
            para.append(l); words += len(l.split())
        cont = l.endswith("…") or l.endswith(":")
        if n in images:
            flush(); out.append("[[img:" + images[n] + "]]")
        elif words >= maxw and not cont:
            flush()
    flush()
    return "\n\n".join(out) + "\n"
