#!/usr/bin/env python3
"""SPC삼립 Gemini Enterprise 교육 사이트 생성기: content_admin.py + content_user.py -> site/index.html
관리자 탭은 인증 방식 A(Google ID: SCIM+SSO) / B(WIF) 경로를 data-path로 나눠 보여 준다."""
import html, importlib.util, pathlib

ROOT = pathlib.Path(__file__).parent
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

A = load("content_admin"); U = load("content_user")

def fig(src, cap):
    return (f'<figure class="shot"><button class="zoom" type="button" data-src="img/{src}.webp" aria-label="크게 보기: {html.escape(cap)}">'
            f'<img src="img/{src}.webp" alt="{html.escape(cap)}" loading="lazy" width="1300" height="732"></button>'
            f'<figcaption>{cap}</figcaption></figure>')

def render_body(s):
    out, i = [], 0
    while True:
        j = s.find("[[fig:", i)
        if j < 0: out.append(s[i:]); break
        k = s.find("]]", j)
        out.append(s[i:j]); name, cap = s[j+6:k].split("|", 1)
        out.append(fig(name.strip(), cap.strip())); i = k + 2
    return "".join(out)

def cid_of(ch, prefix): return f"{prefix}{ch.get('id', ch['no'])}"
def pattr(ch): return f' data-path="{ch["path"]}"' if ch.get("path") else ""

def chapter(ch, prefix):
    cid = cid_of(ch, prefix)
    topics = "".join(
        f'<section class="topic" id="{cid}-{n}"><h3><span class="tn">{ch["no"]}-{n}</span>{t["title"]}</h3>{render_body(t["body"])}</section>'
        for n, t in enumerate(ch["topics"], 1))
    lab = f'<div class="lab"><h4>실습</h4>{render_body(ch["lab"])}</div>' if ch.get("lab") else ""
    src = ""
    if ch.get("sources"):
        src = '<details class="src"><summary>출처와 참고 자료</summary><ul>' + "".join(
            f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in ch["sources"]) + "</ul></details>"
    inthis = "".join(f"<li>{x}</li>" for x in ch["inthis"])
    ptag = {"A": '<span class="ptag pa">A안 Google ID</span>', "B": '<span class="ptag pb">B안 WIF</span>'}.get(ch.get("path"), "")
    return (f'<article class="chap" id="{cid}"{pattr(ch)}><header class="chead"><span class="cno">{ch.get("badge", str(ch["no"])+"장")}</span>'
            f'<div><h2>{ch["title"]}</h2><p class="meta">{ptag}{ch["time"]}{" · "+str(ch["dur"])+"분" if ch["dur"] else ""}</p></div></header>'
            f'<p class="goal"><b>목표</b> {ch["goal"]}</p><ul class="inthis">{inthis}</ul>{topics}{lab}{src}</article>')

def toc(chs, prefix):
    items = []
    for ch in chs:
        cid = cid_of(ch, prefix)
        subs = "".join(f'<li><a href="#{cid}-{n}">{ch["no"]}-{n} {t.get("short", t["title"])}</a></li>'
                       for n, t in enumerate(ch["topics"], 1))
        items.append(f'<li{pattr(ch)}><a class="tc" href="#{cid}">{ch["no"]}. {ch["toc"]}</a><ol>{subs}</ol></li>')
    return "<ol class=\"toc\">" + "".join(items) + "</ol>"

def schedule(chs):
    return "".join(f'<li{pattr(c)}><span class="t">{c["time"]}</span><span class="d">{c["toc"]}</span><span class="m">{c["dur"]}분</span></li>' for c in chs)

def tab(key, label, data, prefix):
    apx = "".join(chapter(c, prefix) for c in getattr(data, "APPENDIX", []))
    apx_toc = ""
    if hasattr(data, "APPENDIX"):
        apx_toc = "<p class=\"toch\">부록</p><ol class=\"toc\">" + "".join(
            f'<li><a class="tc" href="#{cid_of(c, prefix)}">{c["toc"]}</a></li>' for c in data.APPENDIX) + "</ol>"
    sw = getattr(data, "PATHSW", "")
    dp = ' data-path="A"' if sw else ""
    return (f'<div class="panel" id="panel-{key}" role="tabpanel" aria-labelledby="tab-{key}"{dp} {"hidden" if key=="user" else ""}>'
            f'<section class="hero band">{sw}{data.HERO}<div class="sched"><h2 class="sh">{label} 시간표</h2><ol>{schedule(data.CHAPTERS)}</ol></div></section>'
            f'<div class="wrap band"><nav class="side" aria-label="{label} 목차"><p class="toch">목차</p>{toc(data.CHAPTERS, prefix)}{apx_toc}</nav>'
            f'<div class="main">{data.INTRO}{"".join(chapter(c, prefix) for c in data.CHAPTERS)}{apx}</div></div></div>')

page = (ROOT / "template.html").read_text(encoding="utf-8")
page = page.replace("{{ADMIN}}", tab("admin", "관리자 교육", A, "a")).replace("{{USER}}", tab("user", "사용자 교육", U, "u"))
(ROOT / "site" / "index.html").write_text(page, encoding="utf-8")
print("written", len(page))
