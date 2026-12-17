"""Small HTML helpers for the Saudi-priority draft guides (Nov 2026 test run).

Every text item is a pair (English, Arabic) so the two languages stay side by side
and reviewers can compare them line by line. Nothing here writes clinical content.
"""
import html
import re

P = "xx"  # CSS prefix for the page being built; set with set_prefix()


def set_prefix(p):
    global P
    P = p


def rtlfix(s):
    """In Arabic text, keep a closing bracket on the correct side after Latin letters or digits."""
    parts = re.split(r"(<[^>]+>)", s)
    for i, part in enumerate(parts):
        if not part.startswith("<"):
            parts[i] = re.sub(r"([A-Za-z0-9%°+])\)", r"\1)&rlm;", part)
    return "".join(parts)


def c(*nums):
    """Source marker, e.g. c(1, 3) gives [1,3] linking to the sources list."""
    return '<sup class="%s-ref">[%s]</sup>' % (P, ",".join(str(n) for n in nums))


def B(en, ar):
    """Inline bilingual pair."""
    return '<span class="fmg-en">%s</span><span class="fmg-ar" lang="ar">%s</span>' % (en, rtlfix(ar))


def D(en, ar):
    """Block bilingual pair."""
    return '<div class="fmg-en">%s</div><div class="fmg-ar" lang="ar" dir="rtl">%s</div>' % (en, rtlfix(ar))


def ul(items, tag="ul"):
    en = "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % e for e, _ in items), tag)
    ar = "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % a for _, a in items), tag)
    return D(en, ar)


def ol(items):
    return ul(items, "ol")


def para(en, ar):
    return D("<p>%s</p>" % en, "<p>%s</p>" % ar)


def table(head, rows, wide=True):
    def one(lang):
        th = "".join("<th>%s</th>" % h[lang] for h in head)
        body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % cell[lang] for cell in r) for r in rows)
        cls = "%s-table-wrap%s" % (P, " fmg-wide" if wide else "")
        return '<div class="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, th, body)
    return D(one(0), one(1))


ICONS = {
    "glance": "◍", "features": "◐", "dx": "⊕", "ddx": "⇄", "mx": "✚", "special": "◈",
    "prevent": "⊘", "comp": "⚠", "refer": "→", "follow": "↻", "tell": "💬",
}


def block(kind, bid, title, *bodies):
    return ('<div class="%s-block %s-block-%s fmg-block" id="%s"><h3><span class="%s-block-ic">%s</span>%s</h3>%s</div>'
            % (P, P, kind, bid, P, ICONS[kind], B(*title), "".join(bodies)))


def box(kind, bid, title, *bodies):
    """kind: flag (red), local (Saudi context), note (grey), draft (decision needed)."""
    return ('<div class="%s-%s fmg-block" id="%s"><div class="%s-%s-label">%s</div>%s</div>'
            % (P, kind, bid, P, kind, B(*title), "".join(bodies)))


def section(sid, num, title, sub, *blocks):
    return ('<section class="%s-sec fmg-sec" id="%s"><div class="%s-sec-head"><p class="%s-secnum">%s</p>'
            '<h2>%s</h2><p class="%s-subtitle">%s</p></div>%s</section>'
            % (P, sid, P, P, B(*num), B(*title), P, B(*sub), "".join(blocks)))


def sources(items, sid="sources"):
    lis = "".join("<li>%s</li>" % s for s in items)
    return ('<section class="%s-sec fmg-sec" id="%s"><div class="%s-sec-head"><h2>%s</h2><p class="%s-subtitle">%s</p></div>'
            '<ol class="%s-src">%s</ol></section>'
            % (P, sid, P, B("Sources", "المراجع"), P,
               B("Each numbered marker in the text points to one of these. Date accessed: 13 November 2026.",
                 "كل رقم بين قوسين في النص يشير إلى أحد هذه المراجع. تاريخ الاطلاع: 13 نوفمبر 2026."), P, lis))


def text_of(fragment, lang):
    """Plain text of one language from a bilingual fragment (for the search index)."""
    other = "fmg-ar" if lang == "en" else "fmg-en"
    out, depth, skip = [], 0, 0
    for tok in re.split(r"(<[^>]+>)", fragment):
        if tok.startswith("<"):
            if tok.startswith("</"):
                if skip:
                    skip -= 1
                continue
            if tok.endswith("/>") or tok.startswith("<br"):
                continue
            if skip:
                skip += 1
            elif other in tok:
                skip = 1
            continue
        if not skip:
            out.append(tok)
    t = html.unescape(" ".join(out))
    t = re.sub(r"\[\d+(,\d+)*\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()
