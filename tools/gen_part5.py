# -*- coding: utf-8 -*-
# PART 5: merge all parts, write 30 pages + geo redirect stubs, update firebase.json

import re, json, shutil, pathlib

HERE = pathlib.Path(__file__).resolve().parent
__file__ = HERE / "gen_part5.py"
_g = {}
_g["__file__"] = str(HERE / "gen_part5.py")
for part in ["gen_game_site.py", "gen_part2.py", "gen_part3.py", "gen_part4.py"]:
    code = (HERE / part).read_text(encoding="utf-8")
    exec(compile(code, part, "exec"), _g)

OUT = _g["OUT"]
LANGS = _g["LANGS"]
page_index = _g["page_index"]
page_support = _g["page_support"]
page_support_app = _g["page_support_app"]
page_support_addin = _g["page_support_addin"]
page_legal = _g["page_legal"]
PRIVACY = _g["PRIVACY"]
TERMS = _g["TERMS"]
SAPP = _g["SAPP"]
SADDIN = _g["SADDIN"]
T = _g["T"]

# 1) write 5 x 6 localized pages
OUT.mkdir(parents=True, exist_ok=True)
count = 0
for lang in LANGS:
    d = OUT / lang
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page_index(lang), encoding="utf-8"); count += 1
    (d / "support.html").write_text(page_support(lang), encoding="utf-8"); count += 1
    (d / "support-app.html").write_text(page_support_app(lang), encoding="utf-8"); count += 1
    (d / "support-addin.html").write_text(page_support_addin(lang), encoding="utf-8"); count += 1
    (d / "privacy.html").write_text(page_legal(lang, PRIVACY, "privacy"), encoding="utf-8"); count += 1
    (d / "terms.html").write_text(page_legal(lang, TERMS, "terms"), encoding="utf-8"); count += 1
print("localized pages written:", count)

# 2) root pages become geo/language redirect stubs
REDIRECT_JS = """
(function(){
  var page = document.body.getAttribute('data-page');
  function go(l){
    var map = {index:'', support:'support', 'support-app':'support/app', 'support-addin':'support/addin', privacy:'privacy', terms:'terms'};
    var tail = map[page] || '';
    location.replace('/' + l + (tail ? '/' + tail : '/'));
  }
  var C2L = {VN:'vi', FR:'fr', ES:'es', DE:'de'};
  function byCountry(code){ return C2L[(code||'').toUpperCase()]; }
  function byNavLang(){
    var ls = (navigator.languages || [navigator.language || 'en']).join(',');
    for (var i=0;i<ls.length;i++){
      var m = ls.slice(i).match(/^(vi|fr|es|de|en)/i);
      if (m) return m[1].toLowerCase();
    }
    return null;
  }
  function acceptLang(){
    // Fallback: mirror of server Accept-Language guess — reuse navigator only
    return null;
  }
  var lang = null;
  try {
    var xhr = new XMLHttpRequest();
    xhr.open('GET', 'https://www.cloudflare.com/cdn-cgi/trace', true);
    xhr.timeout = 2500;
    xhr.onload = function(){
      try {
        var m = /loc=([A-Z]{2})/.exec(xhr.responseText);
        lang = byCountry(m && m[1]) || byNavLang() || 'en';
      } catch(e) { lang = byNavLang() || 'en'; }
      go(lang);
    };
    xhr.onerror = xhr.ontimeout = function(){ go(byNavLang() || 'en'); };
    xhr.send();
  } catch(e) { go(byNavLang() || 'en'); }
})();
"""

STUB_CSS = """<style>body{margin:0;background:#0f1222;color:#e5e7eb;font-family:"Segoe UI",system-ui,sans-serif;display:grid;place-items:center;height:100vh}.box{text-align:center}.spin{width:34px;height:34px;margin:0 auto 14px;border-radius:50%;border:3px solid rgba(127,86,217,.25);border-top-color:#9f7ae8;animation:s .9s linear infinite}@keyframes s{to{transform:rotate(360deg)}}a{color:#9f7ae8}</style>"""

STUBS = {
 "index.html": "index",
 "support.html": "support",
 "support-app.html": "support-app",
 "support-addin.html": "support-addin",
 "privacy.html": "privacy",
 "terms.html": "terms",
}
for fname, key in STUBS.items():
    (OUT / fname).write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EduPlay Studio</title>
<link rel="icon" type="image/png" href="/favicon.png">
{STUB_CSS}
</head>
<body data-page="{key}">
<div class="box"><div class="spin"></div>
<div style="font-size:13px;color:#9aa6b5">Loading…</div>
<div style="margin-top:10px;font-size:12px"><a href="/en/{key if key not in ("index",) else ""}">English version</a></div>
</div>
<script>{REDIRECT_JS}</script>
</body>
</html>""", encoding="utf-8")
print("redirect stubs written:", len(STUBS))

# 3) update firebase.json rewrites for /{lang}/... BEFORE the catch-all
fj = OUT / "firebase.json"
cfg = json.loads(fj.read_text(encoding="utf-8"))
rws = cfg["hosting"]["rewrites"]
# rebuild rewrites deterministically: keep only ppt-addin entries, then base + lang rules + catch-all
ppt = [r for r in cfg["hosting"]["rewrites"] if str(r.get("source","")).startswith("/ppt-addin/")]
rws = list(ppt) + [
    {"source": "/", "destination": "/index.html"},
    {"source": "/support", "destination": "/support.html"},
    {"source": "/support/addin", "destination": "/support-addin.html"},
    {"source": "/support/addin/**", "destination": "/support-addin.html"},
    {"source": "/support/app", "destination": "/support-app.html"},
    {"source": "/support/app/**", "destination": "/support-app.html"},
    {"source": "/support/**", "destination": "/support.html"},
    {"source": "/privacy", "destination": "/privacy.html"},
    {"source": "/privacy/**", "destination": "/privacy.html"},
    {"source": "/terms", "destination": "/terms.html"},
    {"source": "/terms/**", "destination": "/terms.html"},
]
for lang in LANGS:
    rws += [
        {"source": f"/{lang}", "destination": f"/{lang}/index.html"},
        {"source": f"/{lang}/support", "destination": f"/{lang}/support.html"},
        {"source": f"/{lang}/support/app", "destination": f"/{lang}/support-app.html"},
        {"source": f"/{lang}/support/addin", "destination": f"/{lang}/support-addin.html"},
        {"source": f"/{lang}/support/**", "destination": f"/{lang}/support.html"},
        {"source": f"/{lang}/support/app/**", "destination": f"/{lang}/support-app.html"},
        {"source": f"/{lang}/support/addin/**", "destination": f"/{lang}/support-addin.html"},
        {"source": f"/{lang}/privacy", "destination": f"/{lang}/privacy.html"},
        {"source": f"/{lang}/privacy/**", "destination": f"/{lang}/privacy.html"},
        {"source": f"/{lang}/terms", "destination": f"/{lang}/terms.html"},
        {"source": f"/{lang}/terms/**", "destination": f"/{lang}/terms.html"},
        {"source": f"/{lang}/**", "destination": f"/{lang}/index.html"},
    ]
rws += [
    {"source": "/20.11", "destination": "/20.11.html"},
    {"source": "/20.11/**", "destination": "/20.11.html"},
    {"source": "**", "destination": "/firebase_viewer.html"},
]
cfg["hosting"]["rewrites"] = rws
cfg["hosting"]["rewrites"] = rws
import os
hds = cfg["hosting"].setdefault("headers", [])
hds[:] = [h for h in hds if not str(h.get("source","")).startswith("/vi") and not str(h.get("source","")).startswith("/en") and not str(h.get("source","")).startswith("/fr") and not str(h.get("source","")).startswith("/es") and not str(h.get("source","")).startswith("/de")]
for lang in LANGS:
    hds.append({"source": f"/{lang}", "headers": [{"key": "Cache-Control", "value": "no-cache"}]})
    hds.append({"source": f"/{lang}/**", "headers": [{"key": "Cache-Control", "value": "no-cache"}]})
tmp = fj.with_suffix(".json.tmp")
tmp.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
os.replace(tmp, fj)
print("firebase.json updated: rewrites =", len(rws))
