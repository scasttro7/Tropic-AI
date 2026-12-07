"""Build docs/web/index.html: one self-contained file (no network, nothing is uploaded)."""
import json
from pathlib import Path

from tropic_ai.domains import PACKS_DIR, list_domains, load_profile

ROOT = Path(__file__).resolve().parents[1]
profiles = {}
for n in list_domains():
    p = load_profile(n)
    profiles[n] = {"name": p.name, "title": p.title, "maturity": p.maturity,
                   "required_fields": list(p.required_fields), "chain_fields": list(p.chain_fields),
                   "relations": list(p.relations), "rules": list(p.rules), "reviewers_needed": p.reviewers_needed}
from tropic_ai.integration import source_registry
profiles["tropical"]["source_types"] = source_registry()
js = (ROOT / "docs/web/tropic.js").read_text(encoding="utf-8")
html = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TROPIC-AI: verificação mecânica de afirmações científicas / mechanical check of scientific claims</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px;color:#1d2b24}}
h1{{font-size:1.4rem;margin:.2em 0}} textarea,select,button{{font:inherit;width:100%;box-sizing:border-box;margin:.3em 0}}
textarea{{min-height:170px;font-family:ui-monospace,monospace;font-size:13px}} button{{padding:.6em;background:#1f6b4a;color:#fff;border:0;border-radius:6px;cursor:pointer}}
.note{{background:#fff7e0;border-left:4px solid #d9a400;padding:8px 12px;margin:10px 0;font-size:.92rem}}
.f{{border-left:4px solid #b3412c;background:#fbeeea;padding:6px 10px;margin:8px 0}} .ok{{border-color:#1f6b4a;background:#e9f5ee}}
small{{color:#4a5a52}} code{{background:#eef2ef;padding:0 3px}}
</style></head><body>
<h1>TROPIC-AI · verificação mecânica / mechanical check</h1>
<p><small>Tudo roda no seu navegador. Nada é enviado a nenhum servidor. / Everything runs in your browser. Nothing is uploaded.</small></p>
<div class="note">Esta página só faz checagens <b>lexicais e de campos</b>: ela sinaliza candidatos para revisão humana, não decide nada. Pacotes marcados <i>experimental</i> não foram revisados por especialistas da área. / This page does lexical and field checks only; it flags candidates for human review and decides nothing. Packs marked <i>experimental</i> have not been reviewed by domain experts.</div>
<label>Domínio / Domain <select id="dom"></select></label>
<div id="mat" class="note"></div>
<label>Afirmações (JSON, lista) / Claims (JSON list) <textarea id="claims"></textarea></label>
<label>Texto do manuscrito (opcional) / Narrative text (optional) <textarea id="narr" style="min-height:100px"></textarea></label>
<button id="go">Checar / Check</button><button id="ex" style="background:#5b6b63">Carregar exemplo / Load example</button>
<div id="out"></div>
<script id="profiles" type="application/json">{json.dumps(profiles, ensure_ascii=False)}</script>
<script>{js}</script>
<script>
const P=JSON.parse(document.getElementById('profiles').textContent);
const dom=document.getElementById('dom'),mat=document.getElementById('mat'),out=document.getElementById('out');
Object.keys(P).forEach(k=>{{const o=document.createElement('option');o.value=k;o.textContent=k+' ('+P[k].maturity+')';dom.appendChild(o);}});
const EX={{"bioinformatics":[{{"claim_id":"c1","claim":"940 genes were differentially expressed after treatment","status":"empirically-supported","source":"","relation":"associational"}}],
"molecular-biology":[{{"claim_id":"c1","claim":"TF1 regulates G2","status":"empirically-supported","relation":"associational"}}],
"legal":[{{"claim_id":"c1","claim":"REsp 1.764.321 established strict liability","status":"empirically-supported","relation":"binding"}}],
"natural-products":[{{"claim_id":"c1","claim":"A casca cura a malária","status":"supported-by-heuristic","relation":"traditional-use"}}],
"tropical":[{{"claim_id":"a","claim":"cobertura florestal caiu","status":"empirically-supported","scale":"30 m","period":"2015-2020"}},{{"claim_id":"b","claim":"percepção de risco","status":"empirically-supported","scale":"comunidade","period":"2023"}}]}};
function sync(){{const p=P[dom.value];mat.textContent=p.title+' — '+p.maturity+(p.maturity==='experimental'?': NÃO revisado por especialistas / NOT reviewed by experts. ':'. ')+p.reviewers_needed;}}
dom.onchange=sync;sync();
document.getElementById('ex').onclick=()=>{{document.getElementById('claims').value=JSON.stringify(EX[dom.value],null,2);}};
document.getElementById('go').onclick=()=>{{
  out.innerHTML='';let claims;
  try{{claims=JSON.parse(document.getElementById('claims').value||'[]');if(!Array.isArray(claims))throw new Error('lista / list');}}catch(e){{out.textContent='JSON inválido / invalid JSON: '+e.message;return;}}
  const fs=TropicAI.check(P[dom.value],claims,document.getElementById('narr').value);
  const h=document.createElement('p');h.innerHTML='<b>'+fs.length+'</b> sinalizações / flags. Nenhuma validação humana registrada: todas as afirmações permanecem em quarentena até uma pessoa validar. / No human validation recorded: all claims stay quarantined until a person validates them.';out.appendChild(h);
  if(!fs.length){{const d=document.createElement('div');d.className='f ok';d.textContent='Nenhuma sinalização mecânica. Isso não significa que a afirmação está correta. / No mechanical flags. This does not mean the claim is correct.';out.appendChild(d);}}
  fs.forEach(f=>{{const d=document.createElement('div');d.className='f';const b=document.createElement('b');b.textContent=f.label+' ('+f.claim_id+')';d.appendChild(b);d.appendChild(document.createElement('br'));d.appendChild(document.createTextNode(f.reason));out.appendChild(d);}});
}};
</script></body></html>"""
(ROOT / "docs/web/index.html").write_text(html, encoding="utf-8")
print("wrote docs/web/index.html", len(html), "bytes")
