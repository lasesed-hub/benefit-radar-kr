#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""혜택레이더(benefit-radar-kr) 정적 검증 스크립트.

실행:
    python3 tools/validate.py

검사 항목:
  1) manifest.json JSON 문법·필수 필드·아이콘 파일/픽셀 크기
  2) data.js 데이터 문법(JSON)과 필수 필드·중복 ID·날짜·URL 형식·개수
  3) index.html / privacy.html 파싱, 필수 DOM ID, 중복 ID, 로컬 자원 존재 여부
  4) 인라인 JS / sw.js / data.js 문법 (esprima)
  5) sw.js 캐시 목록 파일 존재 여부, 광고 슬롯 주석·요소 존재
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
warnings = []


def fail(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


def rel_exists(path):
    p = path.split("#")[0].split("?")[0]
    if not p or p.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
        return True
    if p.startswith("./"):
        p = p[2:]
    if p in ("", "."):
        return True
    return os.path.exists(os.path.join(ROOT, p))


# ---------------------------------------------------------------- 1. manifest
manifest = None
try:
    manifest = json.loads(read("manifest.json"))
except Exception as e:
    fail("manifest.json JSON 파싱 실패: %s" % e)

if isinstance(manifest, dict):
    for key in ("name", "short_name", "start_url", "display", "theme_color", "background_color", "icons"):
        if key not in manifest:
            fail("manifest.json 필수 키 누락: %s" % key)
    if manifest.get("display") not in ("standalone", "fullscreen", "minimal-ui"):
        fail("manifest.json display 값이 설치형이 아님: %r" % manifest.get("display"))
    icons = manifest.get("icons", [])
    if not any(i.get("sizes") == "192x192" for i in icons):
        fail("manifest.json 192x192 아이콘 없음")
    if not any(i.get("sizes") == "512x512" for i in icons):
        fail("manifest.json 512x512 아이콘 없음")
    if not any(i.get("purpose") == "maskable" for i in icons):
        warn("maskable 아이콘이 manifest에 없음")
    try:
        from PIL import Image
        for ic in icons:
            src = ic.get("src", "")
            path = src[2:] if src.startswith("./") else src
            full = os.path.join(ROOT, path)
            if not os.path.exists(full):
                fail("manifest 아이콘 파일 없음: %s" % src)
                continue
            with Image.open(full) as im:
                want = tuple(int(x) for x in ic.get("sizes", "0x0").split("x"))
                if im.size != want:
                    fail("아이콘 크기 불일치 %s: 실제 %s, manifest %s" % (src, im.size, want))
    except ImportError:
        warn("PIL이 없어 아이콘 픽셀 검증을 건너뜀")
    for sc in manifest.get("shortcuts", []):
        if not sc.get("url", "").startswith("./index.html#"):
            fail("manifest shortcut url 형식 이상: %r" % sc.get("url"))

# ---------------------------------------------------------------- 2. data.js
data_src = read("data.js")
m = re.search(r"window\.BR_DATA\s*=\s*(\{.*\})\s*;\s*$", data_src, re.S)
data = None
if not m:
    fail("data.js에서 window.BR_DATA = {...}; 패턴을 찾지 못함")
else:
    try:
        data = json.loads(m.group(1))
    except Exception as e:
        fail("data.js 데이터 JSON 파싱 실패: %s" % e)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONTH_RE = re.compile(r"^\d{4}-\d{2}$")
URL_RE = re.compile(r"^https://")

if isinstance(data, dict):
    meta = data.get("meta", {})
    if not DATE_RE.match(meta.get("updatedAt", "")):
        fail("meta.updatedAt 형식 오류: %r" % meta.get("updatedAt"))

    birthday = data.get("birthday", [])
    if len(birthday) != 19:
        fail("birthday 개수가 19가 아님: %d" % len(birthday))
    for it in birthday:
        for k in ("id", "cat", "icon", "brand", "short", "detail", "timing", "tierText", "how", "verified", "url"):
            if not it.get(k):
                fail("birthday[%s] 필드 누락: %s" % (it.get("id"), k))
        if not isinstance(it.get("any"), bool) or not isinstance(it.get("free"), bool):
            fail("birthday[%s] any/free 불리언 아님" % it.get("id"))
        if not DATE_RE.match(it.get("verified", "")):
            fail("birthday[%s] verified 날짜 형식 오류" % it.get("id"))
        if not URL_RE.match(it.get("url", "")):
            fail("birthday[%s] url https 아님: %s" % (it.get("id"), it.get("url")))

    benefits = data.get("benefits", [])
    if len(benefits) < 5:
        fail("benefits 개수가 너무 적음: %d" % len(benefits))
    for it in benefits:
        for k in ("id", "cat", "catLabel", "icon", "title", "org", "status", "statusLabel", "amount", "summary", "target", "how", "when", "verified", "url"):
            if not it.get(k):
                fail("benefit[%s] 필드 누락: %s" % (it.get("id"), k))
        if it.get("dday") and not DATE_RE.match(it["dday"]):
            fail("benefit[%s] dday 형식 오류: %r" % (it.get("id"), it.get("dday")))
        if not DATE_RE.match(it.get("verified", "")):
            fail("benefit[%s] verified 날짜 형식 오류" % it.get("id"))
        if not URL_RE.match(it.get("url", "")):
            fail("benefit[%s] url https 아님: %s" % (it.get("id"), it.get("url")))

    contests = data.get("contests", [])
    if len(contests) < 10:
        fail("contests 개수가 너무 적음: %d" % len(contests))
    for it in contests:
        for k in ("id", "type", "org", "title", "prize", "deadline", "verified", "url"):
            if not it.get(k):
                fail("contest[%s] 필드 누락: %s" % (it.get("id"), k))
        if it.get("type") not in ("quiz", "survey", "contest", "vote", "comment"):
            fail("contest[%s] type 값 이상: %r" % (it.get("id"), it.get("type")))
        if not DATE_RE.match(it.get("deadline", "")):
            fail("contest[%s] deadline 형식 오류: %r" % (it.get("id"), it.get("deadline")))
        ann = it.get("announce", "")
        if ann and not (DATE_RE.match(ann) or MONTH_RE.match(ann)):
            fail("contest[%s] announce 형식 오류: %r" % (it.get("id"), ann))
        if not DATE_RE.match(it.get("verified", "")):
            fail("contest[%s] verified 날짜 형식 오류" % it.get("id"))
        if not URL_RE.match(it.get("url", "")):
            fail("contest[%s] url https 아님: %s" % (it.get("id"), it.get("url")))

    all_ids = [("birthday", x["id"]) for x in birthday] + [("benefit", x["id"]) for x in benefits] + [("contest", x["id"]) for x in contests]
    seen = set()
    for t, i in all_ids:
        if (t, i) in seen:
            fail("중복 ID: %s:%s" % (t, i))
        seen.add((t, i))

# ---------------------------------------------------------------- 3. HTML
from lxml import html as LH

index_src = read("index.html")
try:
    doc = LH.fromstring(index_src)
except Exception as e:
    fail("index.html 파싱 실패: %s" % e)
    doc = None

if doc is not None:
    ids = [el.get("id") for el in doc.xpath("//*[@id]")]
    dup_ids = sorted({i for i in ids if ids.count(i) > 1})
    if dup_ids:
        fail("index.html 중복 id: %s" % ", ".join(dup_ids))

    required_ids = [
        "dataStamp", "globalSearch", "searchClear", "offlineBar", "btnInstall",
        "panel-home", "panel-birthday", "panel-benefits", "panel-my", "panel-search",
        "homeHero", "homeStale", "homeSchedule", "homePicks", "homeContests", "homeFoot",
        "bDoneNum", "bTotalNum", "bProgBar", "bCatChips", "btnAny", "btnFree", "bCount", "bList",
        "benefitSeg", "policyView", "contestView", "pCatChips", "pList", "cTypeChips", "btnOnlyOpen", "cCount", "cList",
        "myStats", "mySeg", "myFavView", "myDoneView", "myInfoView", "myFavList", "myDoneList",
        "birthInput", "birthSave", "birthClear", "exportBtn", "importBtn", "importFile", "resetBtn", "proCard", "appInfoText",
        "searchResults", "toast",
        "ad-slot-home", "ad-slot-birthday", "ad-slot-benefits"
    ]
    for rid in required_ids:
        if rid not in ids:
            fail("index.html 필수 id 누락: %s" % rid)

    nav_tabs = doc.xpath("//nav[contains(@class,'bottom-nav')]//button[@data-tab]/@data-tab")
    if nav_tabs != ["home", "birthday", "benefits", "my"]:
        fail("하단 탭 구성이 다름: %r" % nav_tabs)

    # 모든 JS가 참조하는 #id가 HTML에 있는지 검사 (qs('...') 패턴)
    script_src_all = "\n".join(doc.xpath("//script[not(@src)]/text()"))
    for ref in set(re.findall(r"qs\(['\"]([A-Za-z0-9_-]+)['\"]\)", script_src_all)):
        if ref not in ids:
            fail("JS가 참조하는 id가 HTML에 없음: %s" % ref)
    for ref in set(re.findall(r"getElementById\(['\"]([A-Za-z0-9_-]+)['\"]\)", script_src_all)):
        if ref not in ids:
            fail("JS getElementById 대상이 HTML에 없음: %s" % ref)

    # 로컬 자원 참조 확인
    for el in doc.xpath("//*[@src or @href]"):
        for attr in ("src", "href"):
            v = el.get(attr)
            if v and not rel_exists(v):
                fail("index.html 로컬 자원 없음: <%s %s=%r>" % (el.tag, attr, v))

    # 광고 슬롯
    ad_slots = doc.xpath("//*[contains(@class,'ad-slot')]/@data-ad-slot")
    if sorted(ad_slots) != ["benefits-bottom", "birthday-bottom", "home-top"]:
        fail("광고 슬롯 data-ad-slot 구성이 다름: %r" % ad_slots)
    if len(re.findall(r"AD SLOT", index_src)) < 3:
        warn("광고 슬롯 주석(AD SLOT)이 3개 미만")
    if "ADS" not in index_src and "adsbygoogle" not in index_src:
        warn("애드센스 예시 주석이 없음")

    # style 태그 CSS 중괄호 균형
    for i, css in enumerate(doc.xpath("//style/text()")):
        if css.count("{") != css.count("}"):
            fail("index.html style #%d 중괄호 불균형: { %d / } %d" % (i, css.count("{"), css.count("}")))

    # 인라인 스크립트 추출
    inline_scripts = doc.xpath("//script[not(@src)]/text()")
else:
    inline_scripts = []

# privacy.html
priv_src = read("privacy.html")
try:
    pdoc = LH.fromstring(priv_src)
except Exception as e:
    fail("privacy.html 파싱 실패: %s" % e)
    pdoc = None
if pdoc is not None:
    if not pdoc.xpath("//a[@href='./index.html']"):
        fail("privacy.html에 index.html로 돌아가는 링크 없음")
    for el in pdoc.xpath("//*[@src or @href]"):
        for attr in ("src", "href"):
            v = el.get(attr)
            if v and not rel_exists(v):
                fail("privacy.html 로컬 자원 없음: <%s %s=%r>" % (el.tag, attr, v))

# ---------------------------------------------------------------- 4. JS syntax
try:
    import esprima
except ImportError:
    esprima = None
    warn("esprima 미설치 — JS 문법 검증 건너뜀 (pip install esprima)")

if esprima is not None:
    js_targets = [("data.js", data_src), ("sw.js", read("sw.js"))]
    for i, s in enumerate(inline_scripts):
        js_targets.append(("index.html <script> #%d" % (i + 1), s))
    for name, src in js_targets:
        try:
            esprima.parseScript(src)
        except Exception as e:
            line = getattr(getattr(e, "lineNumber", None), "__int__", lambda: None)()
            fail("JS 문법 오류 %s (line %s): %s" % (name, line, e))
    # CSS/HTML에 남아있는 JS 문법 검증 끝

# ---------------------------------------------------------------- 5. sw.js
sw_src = read("sw.js")
shell = re.search(r"APP_SHELL\s*=\s*\[(.*?)\];", sw_src, re.S)
if not shell:
    fail("sw.js에서 APP_SHELL 목록을 찾지 못함")
else:
    for p in re.findall(r"'([^']+)'", shell.group(1)):
        if p in ("./", "."):
            if not os.path.exists(os.path.join(ROOT, "index.html")):
                fail("sw.js 캐시 대상 index.html 없음")
            continue
        target = p[2:] if p.startswith("./") else p
        if not os.path.exists(os.path.join(ROOT, target)):
            fail("sw.js 캐시 목록 파일 없음: %s" % p)
if "serviceWorker.register('./sw.js')" not in index_src:
    fail("index.html에 서비스 워커 등록 코드 없음")

# ---------------------------------------------------------------- 결과
print("== 혜택레이더 검증 ==")
if isinstance(data, dict):
    print("데이터: 생일 %d · 지원금 %d · 공모 %d (기준 %s)" % (
        len(data.get("birthday", [])), len(data.get("benefits", [])),
        len(data.get("contests", [])), data.get("meta", {}).get("updatedAt")))
print("파일: " + ", ".join(sorted(
    os.path.relpath(os.path.join(dp, f), ROOT)
    for dp, _, fs in os.walk(ROOT)
    if ".git" not in dp.replace("\\", "/").split("/") and "__pycache__" not in dp
    for f in fs
)))
if warnings:
    print("\n[경고 %d]" % len(warnings))
    for w in warnings:
        print(" - " + w)
if errors:
    print("\n[실패 %d]" % len(errors))
    for e in errors:
        print(" ✗ " + e)
    sys.exit(1)
print("\n모든 검증 통과 (오류 0)")
