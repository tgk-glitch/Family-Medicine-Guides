#!/usr/bin/env python3
"""Build the Saudi-priority draft guides (test run, November 2026).

Usage:  python3 tools/saudi-priority-source/build.py            (draft banner on)
        python3 tools/saudi-priority-source/build.py --final    (after the Medical Editor signs off)

Writes src/infectious-disease.html, src/heat-illness.html and src/immunization.html,
refreshes their entries in src/search-index.js, and writes REVIEW.md next to this script:
the list of lines that carry no source marker and therefore need the editor's sign-off.

The page styles are taken from src/counselling.html (the house design system) and re-toned,
so there is one source of truth for the look. Safe to run again: it replaces its own output.
"""
import importlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent.parent / "src"
sys.path.insert(0, str(HERE))
import h  # noqa: E402

FINAL = "--final" in sys.argv
REVIEWED = "13 November 2026"
REVIEWED_AR = "13 نوفمبر 2026"

PAGES = [("content_infectious", ["HAJJ", "BRU"]), ("content_heat", ["HEAT"]), ("content_immunization", ["SCHEDULE"])]


def house_css(prefix, tone, soft, line):
    page = (SRC / "counselling.html").read_text(encoding="utf8")
    css = page[page.index("<style>") + 7: page.index("</style>")]
    css = css.replace("cs-", prefix + "-")
    css = css.replace("--tone:#9C4F2E", "--tone:" + tone).replace("--tone-soft:#F8EFE9", "--tone-soft:" + soft)
    css = css.replace("--tone-line:#E8CDBE", "--tone-line:" + line).replace("#F1DFD3", line)
    assert "--tone:" + tone in css, "house CSS changed: tone variable not found"
    extra = """
  /* additions for the Saudi-priority guides */
  .%(p)s-ref{font-family:'JetBrains Mono',monospace;font-size:0.62em;color:var(--tone);margin-inline-start:2px;font-weight:500;white-space:nowrap;}
  .%(p)s-draftbar{background:#FFF4D6;border:1.5px solid #E3C566;border-radius:12px;padding:12px 16px;margin:0 0 16px;font-size:0.88rem;line-height:1.55;color:#5C4708;}
  .%(p)s-draftbar b{color:#4A3804;}
  .%(p)s-draft{background:#FFF8E6;border:1.5px dashed #D9B44A;border-radius:12px;padding:16px 18px;margin:16px 0;}
  .%(p)s-draft-label{font-weight:700;color:#7A5A0A;font-size:0.92rem;margin-bottom:8px;}
  .%(p)s-draft li,.%(p)s-draft p{color:#5C4708;font-size:0.89rem;line-height:1.58;}
  .%(p)s-stamp{font-family:'JetBrains Mono',monospace;font-size:0.72rem;line-height:1.7;color:var(--ink-soft);background:var(--paper-2);border-radius:10px;padding:12px 14px;margin:0 0 14px;}
  html[data-lang="ar"] .%(p)s-stamp,html[data-lang="ar"] .%(p)s-ref{font-family:'IBM Plex Sans Arabic',sans-serif;}
  html[data-lang="ar"] .%(p)s-stamp{font-size:0.8rem;line-height:1.9;}
  html[dir="rtl"] .%(p)s-draftbar,html[dir="rtl"] .%(p)s-stamp{text-align:right;}
""" % {"p": prefix}
    return css.replace("/* FMG-I18N:START */", extra + "\n/* FMG-I18N:START */")


def i18n_js():
    page = (SRC / "counselling.html").read_text(encoding="utf8")
    a = page.index("<!-- FMG-I18N-JS:START -->")
    b = page.index("<!-- FMG-I18N-JS:END -->") + len("<!-- FMG-I18N-JS:END -->")
    return page[a:b]


EARLY = """<script>
(function(){try{var m=location.search.match(/[?&]lang=(ar|en)/);var l=m?m[1]:localStorage.getItem('fmgLang');
if(l==='ar'){var h=document.documentElement;h.lang='ar';h.dir='rtl';h.setAttribute('data-lang','ar');}}catch(e){}})();
</script>"""

FONTS = """<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600;9..144,700&amp;family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@400;500&amp;family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>"""


def render(mod, parts):
    m = mod.META
    p = m["prefix"]
    draft = "" if FINAL else '<div class="%s-draftbar">%s</div>' % (p, h.B(
        "<b>Draft: not final. Needs further review.</b> Written with AI assistance from the sources listed at the end of the page. The Medical Editor has not yet approved it. Do not use it for patient care. Yellow boxes mark open decisions.",
        "<b>مسودة: غير نهائية وتحتاج إلى مراجعة إضافية.</b> صيغت بمساعدة الذكاء الاصطناعي من المصادر المذكورة في آخر الصفحة، ولم يعتمدها المحرر الطبي بعد. لا تُستخدم في رعاية المرضى. المربعات الصفراء تشير إلى قرارات معلّقة."))
    who = ("pending (AI-assisted draft awaiting Dr. Albaraa Albawab)", "قيد الانتظار (مسودة بمساعدة الذكاء الاصطناعي بانتظار د. البراء البواب)") if not FINAL \
        else ("Dr. Albaraa Albawab", "د. البراء البواب")
    stamp = '<p class="%s-stamp">%s</p>' % (p, h.B(
        "Guideline basis: %s · Last reviewed: %s · Next review due: %s · Reviewed by: %s" % (m["basis"], REVIEWED, m["next_review"], who[0]),
        "الأساس الإرشادي: %s · آخر مراجعة: %s · المراجعة القادمة: %s · راجعه: %s" % (m["basis_ar"], REVIEWED_AR, m["next_review_ar"], who[1])))
    chips = "".join('<a class="%s-chip" href="#%s">%s</a>' % (p, cid, h.B(en, ar)) for cid, en, ar in m["chips"])
    body = "".join(getattr(mod, name) for name in parts) + mod.SOURCES
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>%(title)s</title>
<meta content="%(desc)s" name="description"/>
%(early)s
%(fonts)s
<style>%(css)s</style>
</head>
<body>
{%% include "nav.html" %%}
<section class="%(p)s-hero fmg-hero"><div class="wrap">
<div class="fmg-langswitch" role="group" aria-label="Language"><button type="button" data-fmg-lang="en">English</button><button type="button" data-fmg-lang="ar" lang="ar">العربية</button></div>
%(draft)s
<p class="%(p)s-eyebrow">%(eyebrow)s</p>
<h1>%(h1)s</h1>
%(intro)s
</div></section>
<nav class="%(p)s-jump" aria-label="On this page"><div class="%(p)s-jump-inner fmg-jump-inner">%(chips)s</div></nav>
<section class="%(p)s-list fmg-list"><div class="wrap">
%(body)s
</div></section>
<footer><div class="wrap">%(stamp)s%(foot)s</div>{%% include "credit.html" %%}
</footer>
%(js)s
</body>
</html>
""" % dict(title=m["title"], desc=m["desc"], early=EARLY, fonts=FONTS, css=house_css(p, m["tone"], m["soft"], m["line"]),
           p=p, draft=draft, eyebrow=h.B(*m["eyebrow"]), h1=h.B(*m["h1"]), intro=h.D(*m["intro"]), chips=chips,
           body=body, stamp=stamp, js=i18n_js(),
           foot=h.D(
               '<p class="mono">Educational summary for clinicians. Check every dose and service detail against current Saudi guidance and the SFDA before use.</p>',
               '<p class="mono">ملخص تعليمي للأطباء. تحقّق من كل جرعة ومن تفاصيل الخدمات وفق الإرشادات السعودية الحالية وهيئة الغذاء والدواء قبل الاستخدام.</p>'))


def entries(mod, html_text):
    m = mod.META
    out = []
    pat = re.compile(r'<(section|div) class="[^"]*fmg-(sec|block)"[^>]* id="([^"]+)"|<(section|div) class="[^"]*fmg-(sec|block)" id="([^"]+)"')
    hits = [(mt.start(), mt.group(3) or mt.group(6)) for mt in pat.finditer(html_text)]
    for i, (pos, eid) in enumerate(hits):
        end = hits[i + 1][0] if i + 1 < len(hits) else len(html_text)
        chunk = html_text[pos:end]
        hm = re.search(r"<h[23]>(.*?)</h[23]>|-label\">(.*?)</div>", chunk, re.S)
        if not hm:
            continue
        head = hm.group(1) or hm.group(2)
        rest = chunk[hm.end():]
        he, ha = h.text_of(head, "en"), h.text_of(head, "ar")
        he = re.sub(r"^[^\w(]+", "", he)
        ha = re.sub(r"^[^\w(]+", "", ha)
        out.append({"guide": m["file"], "guideTitle": m["guide_title"], "tag": m["tone"], "id": eid,
                    "heading": he, "snippet": h.text_of(rest, "en")[:180],
                    "headingAr": ha, "snippetAr": h.text_of(rest, "ar")[:180]})
    return out


def review_lines(mod, parts):
    """English lines with no source marker of their own and none covering their block or table row.

    Skipped on purpose: the yellow decision boxes (they are questions, not claims) and the quoted
    patient phrases in the 'What to tell' blocks (wording, not new facts).
    """
    rows = []
    for name in parts:
        for blk in re.split(r'(?=<div class="[^"]*fmg-block" id=)', getattr(mod, name)):
            if re.match(r'<div class="\w+-draft ', blk) or "-block-tell " in blk[:80]:
                continue
            en = "".join(re.findall(r'<div class="fmg-en">(.*?)</div><div class="fmg-ar"', blk, re.S))
            covered = any('-ref">' in para for para in re.findall(r"<p>(.*?)</p>", en, re.S))
            lines = re.findall(r"<li>(.*?)</li>", en, re.S)
            for tr in re.findall(r"<tr>(.*?)</tr>", en, re.S):
                if "<td>" in tr and '-ref">' not in tr:
                    lines.append(" | ".join(re.findall(r"<td>(.*?)</td>", tr, re.S)))
            for raw in lines:
                txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", raw)).strip()
                if txt and '-ref">' not in raw and not covered and len(txt) > 25:
                    rows.append(txt)
    return rows


def main():
    all_entries, files, review = [], [], ["# Review sheet: Saudi-priority draft guides", "",
        "Generated by build.py. Lines below carry **no source marker** on the page. Treat each as an",
        "**Inference** that needs Dr. Albawab's sign-off, a source, or removal. Every other clinical line",
        "on the pages carries a numbered marker that points to the page's source list (**Verified** against",
        "that source as read on %s). Patient phrases in the 'What to tell' blocks are wording, not new facts." % REVIEWED, ""]
    for modname, parts in PAGES:
        mod = importlib.import_module(modname)
        h.set_prefix(mod.META["prefix"])
        mod = importlib.reload(mod)  # rebuild fragments with this page's prefix
        page = render(mod, parts)
        assert chr(0x2014) not in page, "em dash found in " + mod.META["file"]
        ids = re.findall(r' id="([^"]+)"', page)
        dup = {i for i in ids if ids.count(i) > 1}
        assert not dup, "duplicate ids: %s" % dup
        (SRC / mod.META["file"]).write_text(page, encoding="utf8")
        files.append(mod.META["file"])
        all_entries += entries(mod, page)
        review += ["## %s" % mod.META["file"], ""] + ["- [ ] %s" % r for r in review_lines(mod, parts)] + [""]

    idx = SRC / "search-index.js"
    s = idx.read_text(encoding="utf8")
    i, j = s.index("["), s.rindex("]")
    data = [e for e in json.loads(s[i:j + 1]) if e["guide"] not in files] + all_entries
    idx.write_text(s[:i] + json.dumps(data, ensure_ascii=False) + s[j + 1:], encoding="utf8")
    (HERE / "REVIEW.md").write_text("\n".join(review), encoding="utf8")
    print("pages:", ", ".join(files), "| search entries added:", len(all_entries), "| index total:", len(data),
          "| mode:", "FINAL" if FINAL else "DRAFT")


if __name__ == "__main__":
    main()
