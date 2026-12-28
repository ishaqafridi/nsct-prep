#!/usr/bin/env python3
"""Builds the static site into docs/.

    pip install markdown==3.7
    python3 build.py                                   # GitHub Pages address
    python3 build.py --base https://nsct.site          # custom domain (also writes CNAME)
"""
import argparse, html, json, re, shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
import markdown

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://ishaqafridi.github.io/nsct-prep")
BASE = ap.parse_args().base.rstrip("/")
UPDATED = date(2026, 12, 28)          # change when content is revised
PUB = "2388677801940905"              # AdSense publisher id
ROOT = Path(__file__).parent
OUT = ROOT / "docs"
SITE = "NSCT Prep Pakistan"
e = html.escape

COURSES = [  # key, slug, name, meta description, card text  (order of Table 3.1 in the framework)
 ("pf","programming-fundamentals","Programming Fundamentals","NSCT 2027 Programming Fundamentals guide: tracing code, integer division, arrays, references, recursion and memory, with 16 practice questions.","Tracing, integer division, arrays, references, recursion"),
 ("oop","object-oriented-programming","Object Oriented Programming","NSCT 2027 OOP guide: virtual functions, constructors, composition and inheritance, interfaces and exceptions, with 16 practice questions.","Dynamic dispatch, composition, interfaces, exceptions"),
 ("db","database-systems","Database Systems","NSCT 2027 Database Systems guide: SQL order, join row counts, normal forms, transactions and indexes, with 16 practice questions.","SQL order, joins, normal forms, transactions"),
 ("ds","data-structures","Data Structures","NSCT 2027 Data Structures guide: stacks, queues, hashing, trees, heaps and graph storage worked by hand, with 16 practice questions.","Stacks, queues, hashing, trees, heaps, graphs"),
 ("sec","information-security","Information Security","NSCT 2027 Information Security guide: keys, hashing, injection, access control, risk and backups, with 16 practice questions.","Cryptography, injection, access control, risk"),
 ("ai","artificial-intelligence","Artificial Intelligence","NSCT 2027 Artificial Intelligence guide: search, A*, minimax, alpha-beta, learning and evaluation, with 16 practice questions.","Search, A*, minimax, learning, evaluation"),
 ("net","computer-networks","Computer Networks","NSCT 2027 Computer Networks guide: subnetting, transfer time, routing, TCP throughput and troubleshooting, with 16 practice questions.","Subnetting, routing, TCP, troubleshooting"),
 ("se","software-engineering","Software Engineering","NSCT 2027 Software Engineering guide: process models, requirements, critical path, testing and design, with 16 practice questions.","Process, requirements, planning, testing, design"),
 ("os","operating-systems","Operating Systems","NSCT 2027 Operating Systems guide: scheduling, synchronisation, deadlock, paging and effective access time, with 16 practice questions.","Scheduling, deadlock, paging, synchronisation"),
 ("algo","analysis-of-algorithms","Analysis of Algorithms","NSCT 2027 Analysis of Algorithms guide: growth, recurrences, greedy, dynamic programming and graphs, with 16 practice questions.","Growth, recurrences, dynamic programming, graphs"),
]
LEVEL = {"U":"Understand","A":"Apply","N":"Analyze","E":"Evaluate"}
QS = json.loads((ROOT/"data/questions.json").read_text("utf8"))

NAV = [("nsct-2027.html","2027 format"),("syllabus.html","Courses"),("prompt-writing.html","Part B"),("practice.html","Practice"),("mock.html","Mock test"),("study-plan.html","Study plan"),("results-2026.html","2026 results")]
FOOT = [("about.html","About"),("contact.html","Contact"),("faq.html","FAQ"),("progress.html","My progress"),("privacy.html","Privacy policy"),("terms.html","Terms")]
LOGO = '<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><rect x="1" y="1" width="28" height="28" rx="7" fill="var(--jade)"/><path d="M8 20V10l7 10V10M19 20l3-10" stroke="var(--jade-ink)" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def rich(s): return re.sub(r"`([^`]+)`", r"<code>\1</code>", e(s, quote=False))

def md(text):
    m = markdown.Markdown(extensions=["tables","fenced_code","toc","md_in_html","sane_lists","attr_list"], extension_configs={"toc":{"toc_depth":"2"}})
    h = m.convert(text)
    h = h.replace("<table>",'<div class="tscroll"><table>').replace("</table>","</table></div>")
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', h)
    return h, [(t["id"], t["name"]) for t in m.toc_tokens]

def page(path, title, desc, body, *, app=False, crumbs=None, index=True):
    up = "../" if "/" in path else ""
    if path == "404.html": up = urlparse(BASE).path + "/"
    url = f"{BASE}/" if path == "index.html" else f"{BASE}/{path}"
    full = title if SITE in title else f"{title} | {SITE}"
    cur = lambda p: ' aria-current="page"' if p == path or (p == "syllabus.html" and path.startswith("courses/")) else ""
    ld = [{"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":f"{BASE}/"}] if path=="index.html" else []
    if crumbs:
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":f"{BASE}/{p}"} for i,(n,p) in enumerate(crumbs+[(title,path)])]})
        cr = '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(f'<a href="{up}{p or "index.html"}">{e(n)}</a>' for n,p in crumbs) + f" / {e(title)}</nav>"
    else: cr = ""
    links = lambda L: "".join(f'<a href="{up}{p}"{cur(p)}>{n}</a>' for p,n in L)
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta name="google-adsense-account" content="ca-pub-{PUB}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{up}style.css">
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-{PUB}"
     crossorigin="anonymous"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html">{LOGO}NSCT Prep</a><nav class="nav" aria-label="Main">{links(NAV)}</nav></div></header>
<main id="main"><div class="wrap">{cr}
{body}
</div></main>
<footer><div class="wrap"><nav class="links" aria-label="Footer">{links(FOOT)}<a href="https://www.hec.gov.pk/english/HECAnnouncements/Pages/NSCT-2027.aspx" rel="noopener">Official HEC NSCT page</a></nav>
<p>{SITE} is an independent study aid and is not affiliated with the Higher Education Commission. Practice questions are original and are not real exam questions.</p></div></footer>
{f'<script src="{up}questions.js"></script><script src="{up}app.js"></script>' if app else ""}
</body>
</html>
'''
    f = OUT/path; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(out, "utf8")
    if index: URLS.append(url)

URLS = []
UP = f"Updated {UPDATED.day} {UPDATED:%B %Y}"
def head(title, lede="", eyebrow=UP): return f'<div class="page-head"><span class="eyebrow">{e(eyebrow)}</span><h1>{e(title)}</h1>{f"<p class=lede>{e(lede)}</p>" if lede else ""}</div>'
def doc(h, toc): 
    t = '<aside class="toc" aria-label="On this page"><b>On this page</b>' + "".join(f'<a href="#{i}">{n}</a>' for i,n in toc) + "</aside>" if len(toc)>2 else ""
    return f'<div class="doc"><article class="prose">{h}</article>{t}</div>'
def cards(up=""): return '<div class="coursecards">' + "".join(f'<a class="ccard" href="{up}courses/{s}.html"><b>{n}</b><span>{c}</span></a>' for _,s,n,_,c in COURSES) + "</div>"

AREAS = [("Operating Systems",33.8,1),("Computer Networks and Cloud",39.4,0),("Data Structures and Algorithms",39.5,0),("Databases",42.1,0),("Cyber Security",47.2,0),("Programming",47.6,0),("Problem Solving and Analytics",49.5,0),("Software Engineering",50.0,0),("AI, Machine Learning and Data",50.7,0),("Web Development",54.1,1)]
def areas():
    r = "".join(f'<div class="dbar"><span class="name">{n}</span><span class="track"><span class="fill" style="display:block;width:{v}%;background:var(--{"rose" if v<45 else "amber" if v<50 else "jade"})"></span></span><span class="val">{f"{v}%" if x else f"~{v:.0f}%"}</span></div>' for n,v,x in AREAS)
    return f'<div class="panel"><div class="dbars">{r}</div><p class="note" style="margin-top:12px">National average by area, NSCT 2026. The dashed line marks 50%. Values with ~ are read from HEC\'s chart.</p></div>'
DIST = [19,80,2193,7679,10323,8277,3558,784,108,17]; assert sum(DIST)==33038
def hist():
    W,H,pl,pt,pb=600,270,14,30,40; bw=(W-2*pl)/10; ih=H-pt-pb; s=""
    for i,v in enumerate(DIST):
        bh=max(v/10323*ih,1); x=pl+i*bw
        s+=f'<rect class="{"bar-fail" if i<5 else "bar-pass"}" x="{x+4:.1f}" y="{pt+ih-bh:.1f}" width="{bw-8:.1f}" height="{bh:.1f}" rx="3"/><text x="{x+bw/2:.1f}" y="{pt+ih-bh-6:.1f}" text-anchor="middle" font-size="11" class="lbl-strong">{v:,}</text><text x="{x+bw/2:.1f}" y="{H-22}" text-anchor="middle" font-size="11">{i*10}–{i*10+9 if i<9 else 100}</text>'
    px=pl+5*bw
    s+=f'<line class="passline" x1="{px}" x2="{px}" y1="6" y2="{pt+ih}"/><text x="{px+8}" y="14" font-size="11" class="lbl-strong">50 marks</text><text x="{W/2}" y="{H-4}" text-anchor="middle" font-size="11">Marks out of 100</text>'
    return f'<figure class="chart-card" style="margin:0"><svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Number of NSCT 2026 candidates in each 10-mark bracket. The largest group, 10,323, scored 40 to 49.">{s}</svg><figcaption>NSCT 2026: candidates in each 10-mark bracket. Red bars are below 50. Source: HEC.</figcaption></figure>'

# ---- build ----
if OUT.exists(): shutil.rmtree(OUT)      # docs/ holds generated files only
OUT.mkdir()
read = lambda p: (ROOT/"content"/p).read_text("utf8")
HOME = ("Home","")

steps = [("Diagnose","Take the 20-question mock. It covers all ten core courses and shows where you are weakest.","mock.html","Start the mock"),("Study","Read the guide for that course and work its examples on paper.","syllabus.html","Course guides"),("Practise","Answer questions with explanations, one course at a time.","practice.html","Practice questions"),("Write","Try the 30-minute prompt task and score yourself on five criteria.","prompt-writing.html","Part B guide")]
page("index.html", f"NSCT 2027 Preparation: Syllabus, Guides and Mock Tests | {SITE}", "Prepare for HEC's NSCT 2027 on 23–24 January: the official format explained, ten core course guides, 160 practice questions, mock tests and a Part B guide.", f'''
<div class="hero"><div class="stack"><span class="eyebrow">HEC National Skill Competency Test</span><h1>Prepare for <em>NSCT 2027</em></h1>
<p class="lede">The test on 23–24 January has a new format: ten core courses, three from your own degree, and a prompt-writing task. This free site follows HEC’s published 2027 framework.</p>
<div class="ctas"><a class="btn btn-primary" href="mock.html">Take a 20-question mock</a><a class="btn btn-ghost" href="nsct-2027.html">See the new format</a></div></div>{hist()}</div>
<div class="sec"><div class="count"><b id="days">23–24 January 2027</b><span>Your university registers you through its NSCT focal person. <a href="nsct-2027.html">What to check</a></span></div></div>
<div class="sec"><div class="sec-head"><h2>What changed this year</h2></div><div class="prose" style="max-width:46rem">
<p>In April 2026, 33,038 students sat the first NSCT. The average was 46.28 out of 100, and 61.4% scored below 50. For 2027 the test is mandatory for every 7th and 8th semester computing student, and the paper has been redesigned.</p>
<ul><li><b>Part A</b> is 2 hours of multiple-choice questions, about 50 to 70 of them, with no negative marking.</li><li><b>Three quarters</b> of Part A comes from ten core courses. The rest comes from three courses of your own degree.</li><li><b>Part B</b> is new: 30 minutes to write one detailed prompt for a realistic problem.</li><li>About <b>75% of the questions</b> ask you to apply, analyze or evaluate. Memorising definitions is not enough.</li></ul>
<p>Read the <a href="nsct-2027.html">full explanation with links to HEC’s documents</a>.</p></div></div>
<div class="sec"><div class="sec-head"><h2>Ten core course guides</h2><p class="lede">Each guide has worked examples, common mistakes, a short revision plan and 16 questions with explanations.</p></div>{cards()}</div>
<div class="sec"><div class="sec-head"><h2>Where students lost marks in 2026</h2><p class="lede">The weakest areas were those that need working out by hand. They also respond best to practice.</p></div>{areas()}<p><a href="results-2026.html">Read the full analysis of the 2026 results</a></p></div>
<div class="sec"><div class="sec-head"><h2>How to use this site</h2></div><div class="steps">{"".join(f'<div class="step"><h3>{i+1}. {t}</h3><p>{d}</p><a href="{u}">{l}</a></div>' for i,(t,d,u,l) in enumerate(steps))}</div>
<p>Short of time? Follow the <a href="study-plan.html">day-by-day plan to 23 January</a>.</p></div>''', app=True)

for f,t,d,l in [
 ("nsct-2027","NSCT 2027 format, dates and marking","NSCT 2027 explained from HEC's framework: test dates, Part A and Part B, course weights, question levels, eligibility and what changed from 2026.","What HEC’s new framework says, and what it leaves open."),
 ("syllabus","NSCT 2027 syllabus and courses","The NSCT 2027 syllabus: ten computing core courses with study guides, and the three domain courses for each of the ten BS programmes.","Ten core courses for everyone, and three from your own degree."),
 ("prompt-writing","Part B: the prompt-writing task","How NSCT 2027 Part B is marked, with weak and strong examples, a 30-minute plan, an original practice scenario and a self-scoring checklist.","How it is marked, how to plan 30 minutes, and a scenario to practise on."),
 ("study-plan","Four-week NSCT study plan","A day-by-day NSCT 2027 study plan from 28 December to 22 January, with mocks, course guides, Part B practice and a one-week version.","Day by day to the January 2027 sitting, with a one-week version."),
 ("results-2026","NSCT 2026 results: what the numbers say","Analysis of HEC's NSCT 2026 results: score distribution, weakest subject areas, pass rates by region, and what they mean for students in 2027.","A closer look at the scores of 33,038 candidates."),
 ("faq","NSCT 2027 questions and answers","Answers to common NSCT 2027 questions: dates, registration, negative marking, number of questions, calculators, languages and Part B.",""),
 ("about","About this site","Who runs NSCT Prep Pakistan, how the guides and questions are made and checked, and what the site does not cover.",""),
 ("contact","Contact and corrections","How to report a wrong answer, ask a question or suggest an improvement to NSCT Prep Pakistan.",""),
 ("privacy","Privacy policy","How NSCT Prep Pakistan handles information, browser storage, cookies and Google AdSense advertising.",""),
 ("terms","Terms of use","The terms for using NSCT Prep Pakistan, an independent study aid not affiliated with HEC.","")]:
    h,toc = md(read(f+".md"))
    h = h.replace("<!--COURSECARDS-->",cards()).replace("<!--HIST-->",hist()).replace("<!--AREAS-->",areas())
    h = h.replace("<!--PROMPTTOOL-->",'<h2 id="score-yourself">Write and score your prompt</h2><div id="promptTool" class="tool panel stack"><p>This tool needs JavaScript. You can also write on paper and use the criteria above.</p></div>')
    assert "<!--" not in h, f
    page(f+".html", t, d, head(t,l)+doc(h,toc), app=f=="prompt-writing", crumbs=[HOME])

for i,(k,s,n,d,_) in enumerate(COURSES):
    h,toc = md(read(f"courses/{s}.md"))
    qs = [q for q in QS if q["c"]==k]; assert len(qs)==16
    items = "".join(f'''<div class="qa"><p class="lv">{j+1} · {LEVEL[q["l"]]}</p><p>{rich(q["q"])}</p>{f'<pre><code>{e(q["code"],quote=False)}</code></pre>' if q["code"] else ""}<ol>{"".join(f"<li>{rich(o)}</li>" for o in q["o"])}</ol><details><summary>Show answer</summary><p><b>{"ABCD"[q["a"]]}. {rich(q["o"][q["a"]])}</b></p><p>{rich(q["e"])}</p></details></div>''' for j,q in enumerate(qs))
    h += f'<h2 id="practice-questions">Practice questions</h2><p>Decide on an answer before you open it. You can also <a href="../practice.html?course={k}">practise these interactively</a>, with the options shuffled and your accuracy saved.</p>{items}'
    prev = COURSES[i-1] if i else None; nxt = COURSES[i+1] if i<9 else None
    h += '<div class="pager">' + (f'<a href="{prev[1]}.html">← {prev[2]}</a>' if prev else "<span></span>") + (f'<a href="{nxt[1]}.html">{nxt[2]} →</a>' if nxt else '<a href="../mock.html">Take a mock test →</a>') + "</div>"
    page(f"courses/{s}.html", n, d, head(n, eyebrow=f"Section I, course {i+1} of 10 · {UP}")+doc(h, toc+[("practice-questions","Practice questions")]), crumbs=[HOME,("Courses","syllabus.html")])

NOJS = "<noscript><p>This page needs JavaScript. The same questions, with answers, are at the end of each <a href='syllabus.html'>course guide</a>.</p></noscript>"
page("practice.html","Practice questions","160 original NSCT 2027 practice questions across ten core courses, with instant explanations. Free, with no account needed.", head("Practice questions","Untimed, with an explanation after every answer.","160 original questions")+f'<div id="practiceRoot" class="stack"></div>{NOJS}<div class="prose" style="max-width:46rem"><h2>Getting more from practice</h2><p>Commit to an answer before looking at the explanation, even if you are unsure. A wrong guess that you then correct is easier to remember than a page you only read.</p><p>For each miss, decide which kind it was: you did not know the fact, you knew it but applied it wrongly, or you misread the question. Each needs a different cure: the course guide, more worked examples, or slower reading.</p><p>Questions carry one of the four levels in HEC’s 2027 framework: Understand, Apply, Analyze and Evaluate. They are original and are not real exam items.</p></div>', app=True, crumbs=[HOME])
page("mock.html","NSCT mock test","Timed NSCT 2027 Section I mock tests of 20, 40 or 60 questions, two minutes per question, with results by course and a review of every miss.", head("NSCT mock test","Section I only: equal numbers of questions from each core course, at two minutes a question.","Timed practice")+f'<div id="mockRoot" class="stack"></div>{NOJS}<div class="prose" style="max-width:46rem"><h2>Before you start</h2><ul><li>Put your phone and calculator away. Calculators are not allowed in the NSCT.</li><li>Keep paper ready for timelines, tables and subnets.</li><li>The timer continues if you change tabs, and the test submits itself when time runs out. Reloading the page ends the attempt.</li><li>Answer everything, because the real test has no negative marking.</li></ul><h2>What this mock leaves out</h2><p>The real Part A also has three domain courses from your degree, worth 25%. Revise those from the <a href="syllabus.html#section-ii">syllabus page</a>. For Part B, use the <a href="prompt-writing.html">prompt-writing guide</a>. Questions are drawn from a bank of 160, so some will repeat if you take several mocks.</p></div>', app=True, crumbs=[HOME])
page("progress.html","My progress","Your practice accuracy and mock history, stored only in your own browser.", head("My progress","Saved in this browser only.","Your practice record")+f'<div id="progressRoot" class="stack"></div>{NOJS}', app=True, crumbs=[HOME], index=False)
page("404.html","Page not found","This page does not exist.", head("Page not found","The address may have changed. Try one of the links above, or start from the home page.","Error 404")+f'<a class="btn btn-primary" href="{urlparse(BASE).path}/">Go to the home page</a>', index=False)

shutil.copy(ROOT/"static/style.css",OUT); shutil.copy(ROOT/"static/app.js",OUT)
(OUT/"questions.js").write_text("window.NSCT_C="+json.dumps([{"k":k,"s":s,"n":n} for k,s,n,_,_ in COURSES])+";window.NSCT_Q="+json.dumps(QS,ensure_ascii=False,separators=(",",":"))+";","utf8")
(OUT/"favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 30"><rect width="30" height="30" rx="7" fill="#0B7A5C"/><path d="M8 20V10l7 10V10M19 20l3-10" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(OUT/"ads.txt").write_text(f"google.com, pub-{PUB}, DIRECT, f08c47fec0942fa0\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in URLS)+"</urlset>\n")
(OUT/".nojekyll").touch()
host = urlparse(BASE).hostname
if not host.endswith("github.io"): (OUT/"CNAME").write_text(host+"\n")
print(f"{len(URLS)} indexed pages -> {OUT}  ({BASE})")
