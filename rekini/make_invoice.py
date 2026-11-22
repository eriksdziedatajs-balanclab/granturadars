#!/usr/bin/env python3
"""Grantu Radars rēķinu ģenerators. Lietošana: python3 make_invoice.py dati.json izvade.pdf
dati.json: {"number","date","due","seller":{name,reg,address,bank,iban,email,phone},
 "buyer":{name,reg?,address?,email?},"items":[{"desc","qty","price"}],"note"?}
IBAN NEGLABĀT krātuvē – to padod tikai izpildes brīdī (no Ērika Gmail veidnes)."""
import json, sys, html, subprocess, tempfile, os
d = json.load(open(sys.argv[1])); out = sys.argv[2]
e = lambda s: html.escape(str(s or ""))
m = lambda v: f"{v:,.2f}".replace(",", " ").replace(".", ",") + " €"
S, B = d["seller"], d["buyer"]
rows = "".join(f"<tr><td>{i+1}</td><td>{e(it['desc'])}</td><td class=r>{e(it.get('qty',1))}</td><td class=r>{m(it['price'])}</td><td class=r>{m(it['price']*it.get('qty',1))}</td></tr>" for i, it in enumerate(d["items"]))
tot = sum(it["price"] * it.get("qty", 1) for it in d["items"])
def words(n):  # summa vārdiem (eiro), līdz 999 999
    o=["","viens","divi","trīs","četri","pieci","seši","septiņi","astoņi","deviņi"]
    t=["desmit","vienpadsmit","divpadsmit","trīspadsmit","četrpadsmit","piecpadsmit","sešpadsmit","septiņpadsmit","astoņpadsmit","deviņpadsmit"]
    dz=["","","divdesmit","trīsdesmit","četrdesmit","piecdesmit","sešdesmit","septiņdesmit","astoņdesmit","deviņdesmit"]
    def h(x):
        r=[]; s,x=divmod(x,100)
        if s: r.append("simts" if s==1 else o[s]+" simti")
        if 10<=x<20: r.append(t[x-10])
        else:
            a,b=divmod(x,10)
            if a: r.append(dz[a])
            if b: r.append(o[b])
        return " ".join(r)
    k,x=divmod(n,1000); r=[]
    if k: r.append("tūkstotis" if k==1 else h(k)+" tūkstoši")
    if x or not r: r.append(h(x) or "nulle")
    return " ".join(r)
eur=int(tot); ct=round((tot-eur)*100)
sw = f"{words(eur).capitalize()} eiro {ct:02d} centi"
buyer = "<br>".join(e(x) for x in [B.get("name"), ("Reģ. Nr. "+B["reg"]) if B.get("reg") else "", B.get("address"), B.get("email")] if x)
doc = f"""<!doctype html><meta charset=utf-8><style>
@page{{size:A4;margin:18mm}}body{{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;color:#0B1F38}}
h1{{font-size:20pt;margin:0}}.top{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:3px solid #1D7A50;padding-bottom:10px}}
.brand{{font-weight:700;font-size:13pt;color:#1D7A50}}.grid{{display:flex;gap:24px;margin:18px 0}}.box{{flex:1;background:#F4EFE6;padding:10px 12px;border-radius:6px}}
.box b{{display:block;font-size:8.5pt;text-transform:uppercase;letter-spacing:.05em;color:#555;margin-bottom:4px}}
table{{width:100%;border-collapse:collapse;margin-top:8px}}th{{background:#0B1F38;color:#fff;text-align:left;padding:6px;font-size:9pt}}td{{padding:7px 6px;border-bottom:1px solid #ddd}}.r{{text-align:right;white-space:nowrap}}
.tot td{{font-weight:700;font-size:12pt;border:none}}.small{{font-size:8.5pt;color:#555;margin-top:24px;line-height:1.5}}</style>
<div class=top><div><div class=brand>Grantu Radars</div><h1>Rēķins Nr. {e(d['number'])}</h1></div>
<div class=r>Datums: <b>{e(d['date'])}</b><br>Apmaksāt līdz: <b>{e(d['due'])}</b></div></div>
<div class=grid><div class=box><b>Pakalpojuma sniedzējs</b>{e(S['name'])}<br>Reģ. Nr. {e(S['reg'])}<br>{e(S['address'])}<br>Banka: {e(S['bank'])}<br>Konts: {e(S['iban'])}<br>{e(S.get('email'))} · {e(S.get('phone'))}</div>
<div class=box><b>Pakalpojuma saņēmējs</b>{buyer}</div></div>
<table><tr><th>Nr.</th><th>Pakalpojums</th><th class=r>Daudz.</th><th class=r>Cena</th><th class=r>Summa</th></tr>{rows}
<tr class=tot><td colspan=4 class=r>Kopā apmaksai:</td><td class=r>{m(tot)}</td></tr></table>
<p>Summa vārdiem: {sw}.</p>
<p>Maksājuma mērķī norādiet: <b>Rēķins Nr. {e(d['number'])}</b></p>
<div class=small>{e(S['name'])} nav reģistrēts PVN maksātājs. PVN netiek piemērots.<br>{e(d.get('note',''))}<br>Rēķins sagatavots elektroniski un ir derīgs bez paraksta.</div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f: f.write(doc); p=f.name
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage();await pg.goto('file://{p}');await pg.pdf({{path:'{os.path.abspath(out)}',format:'A4',printBackground:true}});await b.close()}})()"
subprocess.run(["node","-e",js],check=True); os.unlink(p); print("OK", out, m(tot))
