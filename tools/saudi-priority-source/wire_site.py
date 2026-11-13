#!/usr/bin/env python3
"""Wire the Saudi-priority draft guides into the directory, the menu and the homepage,
and remove topics that were listed twice (November 2026).

Run once from the repository root:  python3 tools/saudi-priority-source/wire_site.py
It stops with an error, changing nothing, if any anchor it expects is missing.
Counts are never typed by hand: they are recounted from the rows after the edits.
"""
import pathlib
import re

SRC = pathlib.Path(__file__).resolve().parent.parent.parent / "src"
F = {k: SRC / v for k, v in dict(cat="categories.html", nav="_includes/nav.html", idx="index.html").items()}
T = {k: p.read_text(encoding="utf8") for k, p in F.items()}

CHEV = ('<svg class="fmg-chev" width="8" height="14" viewBox="0 0 8 14" fill="none"><path d="M1 1l6 6-6 6" '
        'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def span(cat_id):
    """(start, end) of one category's section in the directory and its panel in the menu."""
    c, n = T["cat"], T["nav"]
    a = c.index('id="%s"' % cat_id)
    b = c.find('<section class="dir-cat"', a)
    na = n.index('data-panel="%s"' % cat_id)
    nb = n.find('<div class="fmg-panel"', na)
    return (a, b if b > 0 else len(c)), (na, nb if nb > 0 else len(n))


def cat_row_re(title):
    return re.compile(r'<div class="dir-row dir-planned"><span class="dir-dot" style="background:(#\w+)"></span>'
                      r'<span class="dir-text"><span class="dir-title">%s</span>(?:<span class="dir-sub">.*?</span>)?</span>'
                      r'<span class="dir-pill">Planned</span></div>' % re.escape(title))


def nav_row_re(title):
    return re.compile(r'<div class="fmg-row fmg-row-disabled"><span class="fmg-row-main"><span class="fmg-row-dot" style="background:(#\w+)"></span>'
                      r'<span class="fmg-row-text"><span class="fmg-row-label">%s</span>(?:<span class="fmg-row-sub">.*?</span>)?</span></span>'
                      r'<span class="fmg-plan-pill">Planned</span></div>\s*' % re.escape(title))


def sub_in(key, rng, rx, repl):
    a, b = rng
    part, k = rx.subn(repl, T[key][a:b], count=1)
    assert k == 1, "anchor not found in %s: %s" % (key, rx.pattern[:90])
    T[key] = T[key][:a] + part + T[key][b:]


def planned_cat(color, title, sub):
    s = '<span class="dir-sub">%s</span>' % sub if sub else ""
    return ('<div class="dir-row dir-planned"><span class="dir-dot" style="background:%s"></span><span class="dir-text">'
            '<span class="dir-title">%s</span>%s</span><span class="dir-pill">Planned</span></div>' % (color, title, s))


def planned_nav(color, title, sub):
    s = '<span class="fmg-row-sub">%s</span>' % sub if sub else ""
    return ('<div class="fmg-row fmg-row-disabled"><span class="fmg-row-main"><span class="fmg-row-dot" style="background:%s"></span>'
            '<span class="fmg-row-text"><span class="fmg-row-label">%s</span>%s</span></span><span class="fmg-plan-pill">Planned</span></div>\n'
            % (color, title, s))


def live_cat(color, title, sub, href):
    return ('<a class="dir-row dir-live" href="%s"><span class="dir-dot" style="background:%s"></span><span class="dir-text">'
            '<span class="dir-title">%s</span><span class="dir-sub">%s</span></span><span class="dir-open">Open →</span></a>' % (href, color, title, sub))


def live_nav(color, title, sub, href):
    return ('<a href="%s" class="fmg-row"><span class="fmg-row-main"><span class="fmg-row-dot" style="background:%s"></span>'
            '<span class="fmg-row-text"><span class="fmg-row-label">%s</span><span class="fmg-row-sub">%s</span></span></span>%s</a>\n'
            % (href, color, title, sub, CHEV))


def remove(cat_id, title):
    cr, nr = span(cat_id)
    sub_in("cat", cr, cat_row_re(title), "")
    sub_in("nav", span(cat_id)[1], nav_row_re(title), "")


def retitle(cat_id, old, new, sub):
    sub_in("cat", span(cat_id)[0], cat_row_re(old), lambda m: planned_cat(m.group(1), new, sub))
    sub_in("nav", span(cat_id)[1], nav_row_re(old), lambda m: planned_nav(m.group(1), new, sub))


def go_live(cat_id, title, sub, href, where):
    """where: 'inplace' keeps the row in its topical group; 'top' moves it above the Planned heading."""
    if where == "inplace":
        sub_in("cat", span(cat_id)[0], cat_row_re(title), lambda m: live_cat(m.group(1), title, sub, href))
        sub_in("nav", span(cat_id)[1], nav_row_re(title), lambda m: live_nav(m.group(1), title, sub, href))
        return
    color = cat_row_re(title).search(T["cat"], *span(cat_id)[0]).group(1)
    remove(cat_id, title)
    (a, b), (na, nb) = span(cat_id)
    has_live = "dir-row dir-live" in T["cat"][a:b]
    head = "" if has_live else '<h3 class="dir-group" id="live-%s">Live</h3>' % cat_id[4:]
    sub_in("cat", (a, b), re.compile(r'(<h3 class="dir-group" id="planned[^"]*">Planned</h3>)'),
           lambda m: head + live_cat(color, title, sub, href) + m.group(1))
    nhead = "" if has_live else '<div class="fmg-menu-section-label">Live</div>\n'
    sub_in("nav", (na, nb), re.compile(r'(<div class="fmg-menu-section-label">Planned</div>\s*)'),
           lambda m: nhead + live_nav(color, title, sub, href) + m.group(1))


DRAFT = "draft under review · bilingual"

# ---- 1. Topics listed twice: keep one home for each -----------------------------------------
remove("cat-urgent", "Epistaxis")                       # stays under ENT & Eye
retitle("cat-ent", "Epistaxis", "Epistaxis", "first aid to referral")
remove("cat-peds", "Iron deficiency anemia")            # stays under Hematology
retitle("cat-heme", "Iron deficiency anemia", "Iron deficiency anemia", "children &amp; adults")
remove("cat-peds", "Acute otitis media")                # stays under ENT & Eye
retitle("cat-ent", "Otitis media &amp; externa", "Otitis media &amp; externa", "children &amp; adults")
remove("cat-peds", "Constipation")                      # one guide under Gastroenterology
retitle("cat-gi", "Chronic constipation", "Constipation", "children &amp; adults")
remove("cat-peds", "ADHD assessment")                   # one guide under Mental Health
retitle("cat-mental", "ADHD in adults", "ADHD", "children &amp; adults")
retitle("cat-heme", "Thalassemia &amp; the premarital screening program", "Thalassemia", "carrier states &amp; counselling")
retitle("cat-prevent", "Premarital screening program", "Premarital screening program", "mandatory in KSA")

# ---- 2. The four test-run topics become live (draft) ---------------------------------------
go_live("cat-infx", "Hajj &amp; Umrah health", DRAFT, "infectious-disease.html#hajj-umrah", "top")
go_live("cat-infx", "Brucellosis", DRAFT, "infectious-disease.html#brucellosis", "top")
go_live("cat-urgent", "Heat illness", "Hajj season · " + DRAFT, "heat-illness.html", "top")
go_live("cat-peds", "Saudi immunization schedule", DRAFT, "immunization.html", "inplace")

# ---- 3. "Open now" menu panel ---------------------------------------------------------------
a = T["nav"].index('data-panel="live"')
b = T["nav"].index('<div class="fmg-panel"', a)
new_rows = (live_nav("#7A3E3E", "Infectious Disease", "Hajj &amp; Umrah · brucellosis · draft", "infectious-disease.html")
            + live_nav("#B0392C", "Heat Illness", "heat stroke · Hajj season · draft", "heat-illness.html")
            + live_nav("#C98A2C", "Saudi Immunization Schedule", "birth to 18 years · draft", "immunization.html"))
panel = T["nav"][a:b].rstrip()
assert panel.endswith("</div>"), "unexpected end of the Open now panel"
T["nav"] = T["nav"][:a] + panel[:-6].rstrip() + "\n" + new_rows + "</div>\n" + T["nav"][b:]

# ---- 4. Recount every category from its rows and write the counts everywhere ---------------
CARD = {"cat-mental": "mental-health.html"}  # this homepage card opens the guide itself


def card(cid):
    return re.escape(CARD.get(cid, "categories.html#" + cid))


cats = re.findall(r'<section class="dir-cat" id="(cat-[a-z]+)"', T["cat"])
tot_live = tot_plan = 0
for cid in cats:
    a, b = span(cid)[0]
    live = T["cat"][a:b].count("dir-row dir-live")
    plan = T["cat"][a:b].count("dir-row dir-planned")
    tot_live += live
    tot_plan += plan
    full = "%d live · %d planned" % (live, plan)
    short = full if live else "%d planned" % plan
    sub_in("cat", (a, b), re.compile(r'<p class="dir-count">[^<]*</p>'), '<p class="dir-count">%s</p>' % full)
    rx = re.compile(r'(data-goto="%s"><span class="fmg-row-main"><span class="fmg-row-text"><span class="fmg-row-label">[^<]*</span><span class="fmg-row-sub">)[^<]*(</span>)' % cid)
    T["nav"], k = rx.subn(lambda m: m.group(1) + short + m.group(2), T["nav"], count=1)
    assert k == 1, "menu count row not found for " + cid
    rx = re.compile(r'(<a href="%s" class="cat-card".*?<span class="cat-count">)[^<]*(</span>)' % card(cid), re.S)
    T["idx"], k = rx.subn(lambda m: m.group(1) + short + m.group(2), T["idx"], count=1)
    assert k == 1, "homepage card not found for " + cid

# ---- 5. Homepage card search words follow the directory ------------------------------------
def tags(cid, old, new):
    rx = re.compile(r'(<a href="%s" class="cat-card"[^>]*data-tags=")([^"]*)(")' % card(cid))
    m = rx.search(T["idx"])
    assert m and old in m.group(2), "homepage search word not found: %s / %s" % (cid, old)
    T["idx"] = T["idx"][:m.start(2)] + m.group(2).replace(old, new, 1) + T["idx"][m.end(2):]

tags("cat-urgent", " epistaxis ", " ")
tags("cat-peds", " acute otitis media ", " ")
tags("cat-peds", " constipation ", " ")
tags("cat-peds", " iron deficiency anemia ", " ")
tags("cat-peds", " adhd assessment ", " ")
tags("cat-gi", "chronic constipation", "constipation children adults")
tags("cat-mental", " stigma", " stigma adhd children adults")
tags("cat-heme", "iron deficiency anemia", "iron deficiency anemia children adults")
tags("cat-heme", "thalassemia &amp; the premarital screening program mandatory in ksa", "thalassemia carrier states counselling")
tags("cat-ent", "otitis media &amp; externa", "otitis media &amp; externa children adults")

T["cat"] = T["cat"].replace("across 20 family medicine specialties", "across %d family medicine specialties" % len(cats))

for k, p in F.items():
    p.write_text(T[k], encoding="utf8")
print("categories: %d | live rows: %d | planned rows: %d" % (len(cats), tot_live, tot_plan))
