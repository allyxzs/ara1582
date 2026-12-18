
import argparse,json,sys
from .core import analyze,chart_svg,DEMO
from .server import serve
TITLES={"en":"ARA 1582 — Utility Bill Auditor (demo, 2026-12-18)","pt":"ARA 1582 — Utility Bill Auditor (demonstração, 2026-12-18)","es":"ARA 1582 — Utility Bill Auditor (demostración, 2026-12-18)"}
def show(res,lang="en"):
    print(TITLES.get(lang,TITLES["en"]))
    for i in res["items"]:
        print(f"- {i['label']:<28} {i['amount']:>10.2f}  stake {i['value']:>9.2f}  {i['status']}  {','.join(i['notes'])}")
    print(f"{res['count']} items · total {res['total']:.2f} · stake {res['stake']:.2f} · score {res['score']}%")
    print("Educational planning only — not legal advice.")
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version","version"): print("ara1582 1.0.0"); return 0
    ap=argparse.ArgumentParser(prog="ara1582")
    ap.add_argument("cmd",nargs="?",default="demo",choices=["demo","audit","grafico","serve"])
    ap.add_argument("arg",nargs="?"); ap.add_argument("--lang",default="en",choices=["en","pt","es"])
    a=ap.parse_args(argv)
    if a.cmd=="demo": show(analyze(DEMO),a.lang); return 0
    if a.cmd=="audit":
        if not a.arg: print("usage: ara1582 audit exemplo/bills.json",file=sys.stderr); return 2
        with open(a.arg,encoding="utf-8") as f: data=json.load(f)
        show(analyze(data["bills"]),a.lang); return 0
    if a.cmd=="grafico":
        out=a.arg or "assets/grafico.svg"
        with open(out,"w",encoding="utf-8") as f: f.write(chart_svg())
        print("wrote",out); return 0
    if a.cmd=="serve": serve(); return 0
    return 2
