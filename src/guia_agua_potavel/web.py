import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from . import PORT
from .core import DEMO, guide
from .i18n import I18N

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1046 — Drinking Water Guide</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(1000px 520px at 85% -10%,#155e75,#06202b 62%);color:#ecfeff;min-height:100vh}
.wrap{max-width:1060px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:center}
h1{margin:0;font-size:clamp(26px,4vw,42px)}.sub{color:#a5f3fc;max-width:620px}
.lang{display:flex;gap:6px}.lang button{background:#ffffff14;border:1px solid #ffffff2b;color:#ecfeff;border-radius:999px;padding:8px 14px;cursor:pointer}
.lang button.on{background:#0891b2;font-weight:700}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin-top:18px}
.card{border:1px solid #ffffff24;border-radius:24px;background:linear-gradient(160deg,#ffffff17,#ffffff05);backdrop-filter:blur(14px);padding:20px}
.glass{font-size:64px;text-align:center}.drop{color:#22d3ee}
label.check{display:flex;gap:10px;align-items:flex-start;margin:12px 0;cursor:pointer}
select,input[type=range]{width:100%;margin:8px 0 4px;accent-color:#22d3ee}
select{background:#06202b;color:#ecfeff;border:1px solid #ffffff33;border-radius:12px;padding:10px}
ol.trail{list-style:none;padding:0;margin:0}ol.trail li{display:flex;gap:12px;margin:12px 0;align-items:flex-start}
.num{flex:0 0 30px;height:30px;border-radius:50%;background:#0891b2;display:grid;place-items:center;font-weight:800}
.big{font-size:clamp(30px,5vw,46px);font-weight:800;color:#67e8f9}
button.act{background:#0891b2;color:white;border:0;border-radius:999px;padding:11px 20px;cursor:pointer;font-weight:700}
.note{color:#a5f3fc;font-size:14px}
</style></head><body><div class="wrap">
<header><div><h1 data-i="title"></h1><p class="sub" data-i="subtitle"></p></div>
<div class="lang"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></div></header>
<div class="cols">
<section class="card"><div class="glass">🚰<span class="drop">💧</span>🥛</div>
<label data-i="source"></label>
<select id="source"><option value="tap" data-i="tap"></option><option value="well" data-i="well"></option>
<option value="river" data-i="river"></option><option value="rain" data-i="rain"></option>
<option value="bottled" data-i="bottled"></option></select>
<label class="check"><input type="checkbox" id="clear" checked><span data-i="clear"></span></label>
<label class="check"><input type="checkbox" id="odor"><span data-i="odor"></span></label>
<label class="check"><input type="checkbox" id="outage" checked><span data-i="outage"></span></label>
<label class="check"><input type="checkbox" id="filter" checked><span data-i="filter"></span></label>
<label class="check"><input type="checkbox" id="vulnerable"><span data-i="vulnerable"></span></label>
<label class="check"><input type="checkbox" id="notice"><span data-i="notice"></span></label>
<label><span data-i="stored"></span>: <b id="storedVal">30</b>h</label>
<input type="range" id="stored" min="0" max="96" value="30">
<button class="act" id="reset" data-i="demo"></button></section>
<section class="card"><div class="big" id="risk">–</div><p id="storage"></p>
<h2 data-i="trail"></h2><ol class="trail" id="trail"></ol></section>
</div>
<p class="note" data-i="note"></p><p class="note" data-i="local"></p>
</div><script>
const I18N=__I18N__;
let lang=localStorage.getItem('ara1046-lang')||'en';if(!I18N[lang])lang='en';
let last=null;const $=id=>document.getElementById(id);
function applyLang(){document.documentElement.lang=lang==='pt'?'pt-BR':lang;
 document.querySelectorAll('[data-i]').forEach(e=>e.textContent=I18N[lang][e.dataset.i]);
 document.querySelectorAll('[data-lang]').forEach(b=>b.classList.toggle('on',b.dataset.lang===lang));
 localStorage.setItem('ara1046-lang',lang);if(last)render(last)}
document.querySelectorAll('[data-lang]').forEach(b=>b.onclick=()=>{lang=b.dataset.lang;applyLang()});
function render(r){last=r;$('risk').textContent=I18N[lang]['risk_'+r.risk_level];
 $('storage').textContent=I18N[lang]['storage_'+r.storage_verdict];
 $('trail').innerHTML=r.steps.map((s,i)=>'<li><span class="num">'+(i+1)+'</span><span>'+(I18N[lang]['step_'+s]||s)+'</span></li>').join('')}
let timer;function run(){$('storedVal').textContent=$('stored').value;clearTimeout(timer);
 timer=setTimeout(async()=>{const body={source:$('source').value,clear:$('clear').checked,
  odor_or_taste:$('odor').checked,after_outage_or_repair:$('outage').checked,
  has_filter:$('filter').checked,vulnerable_person:$('vulnerable').checked,
  official_notice:$('notice').checked,stored_hours:+$('stored').value};
  const r=await fetch('/api/guide',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  render(await r.json())},60)}
['source','clear','odor','outage','filter','vulnerable','notice','stored'].forEach(id=>$(id).addEventListener('input',run));
$('reset').onclick=()=>{$('source').value='tap';$('clear').checked=true;$('odor').checked=false;
 $('outage').checked=true;$('filter').checked=true;$('vulnerable').checked=false;
 $('notice').checked=false;$('stored').value=30;run()};
applyLang();run();
</script></body></html>"""


def page_html() -> str:
    return PAGE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))


class Handler(BaseHTTPRequestHandler):
    def _json(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1046", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, guide(DEMO))
        elif self.path == "/":
            data = page_html().encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/guide":
            self._json(404, {"error": "not found"})
            return
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 65536)
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, guide(payload))
        except Exception as exc:  # validation / JSON errors -> 400
            self._json(400, {"error": str(exc)})

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1046 Drinking Water Guide at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
