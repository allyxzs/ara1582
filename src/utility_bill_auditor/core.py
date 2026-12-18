"""ARA 1582 Utility Bill Auditor — core (stdlib only)."""
DEMO=[{'label': '2026-07 water', 'utility': 'water', 'consumption': 14, 'tariff': 6.2, 'fixed_fee': 18, 'taxes': 9.5, 'amount': 114.3, 'paid_late': False}, {'label': '2026-08 water', 'utility': 'water', 'consumption': 15, 'tariff': 6.2, 'fixed_fee': 18, 'taxes': 10.1, 'amount': 121.1, 'paid_late': False}, {'label': '2026-09 water', 'utility': 'water', 'consumption': 31, 'tariff': 6.2, 'fixed_fee': 18, 'taxes': 21.0, 'amount': 248.2, 'paid_late': False}, {'label': '2026-07 energy', 'utility': 'energy', 'consumption': 210, 'tariff': 0.82, 'fixed_fee': 24, 'taxes': 38.0, 'amount': 234.2, 'paid_late': False}, {'label': '2026-08 energy', 'utility': 'energy', 'consumption': 225, 'tariff': 0.82, 'fixed_fee': 24, 'taxes': 40.5, 'amount': 289.0, 'paid_late': True}, {'label': '2026-09 energy', 'utility': 'energy', 'consumption': 198, 'tariff': 0.82, 'fixed_fee': 24, 'taxes': 35.2, 'amount': 221.56, 'paid_late': False}]

import statistics
def analyze(items):
    if not isinstance(items,list) or not items: raise ValueError("bills must be a non-empty list")
    seen=set(); out=[]; total=0.0; stake=0.0; ok=0
    by_util={}
    for b in items: by_util.setdefault(b["utility"],[]).append(float(b["consumption"]))
    med={u:statistics.median(v) for u,v in by_util.items()}
    for b in items:
        cons=float(b["consumption"]); amount=float(b["amount"])
        expected=round(cons*float(b["tariff"])+float(b["fixed_fee"])+float(b["taxes"]),2)
        variance=round(amount-expected,2); notes=[]
        if variance>max(2.0,0.05*expected): notes.append("overcharge"); notes.append("request_reread")
        if med[b["utility"]]>0 and cons>1.4*med[b["utility"]] and len(by_util[b["utility"]])>1: notes.append("consumption_spike")
        if b.get("paid_late"): notes.append("paid_late")
        k=(b["utility"],str(b["label"])[:7])
        if k in seen: notes.append("duplicate_month")
        seen.add(k)
        status="dispute" if "overcharge" in notes else ("check" if notes else "ok")
        if status=="ok": ok+=1
        total+=amount; stake+=max(0.0,variance)
        out.append({"label":b["label"],"amount":round(amount,2),"value":round(max(0.0,variance),2),
                    "expected":expected,"variance":variance,"status":status,"notes":notes})
    return {"count":len(out),"total":round(total,2),"stake":round(stake,2),
            "score":round(100*ok/len(out),1),"items":out}

def chart_svg(items=None):
    res=analyze(items if items is not None else DEMO)
    mx=max([1.0]+[i["value"] for i in res["items"]]); rows=[]
    for idx,it in enumerate(res["items"]):
        w=int(520*it["value"]/mx); y=52+idx*44
        rows.append(f'<text x="20" y="{y+18}" fill="#e2e8f0" font-size="15">{it["label"]}</text>'
                    f'<rect x="300" y="{y}" width="{w}" height="24" rx="7" fill="#fbbf24"/>'
                    f'<text x="{312+w}" y="{y+18}" fill="#e2e8f0" font-size="15">{it["value"]:.2f}</text>')
    h=90+len(res["items"])*44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{h}" viewBox="0 0 980 {h}">'
            f'<rect width="100%" height="100%" fill="#0b1120"/>'
            f'<text x="20" y="36" fill="#f1f5f9" font-size="22" font-family="sans-serif">ARA 1582 — Utility Bill Auditor</text>'
            + "".join(rows) + "</svg>\n")
