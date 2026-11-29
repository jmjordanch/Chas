#!/usr/bin/env python3
"""Recorre colecciones de Anáforas (DSpace), baja cada PDF, extrae texto y borra el PDF."""
import re, html, sys, os, subprocess, time, json
BASE = "https://anaforas.fic.edu.uy"
OUT = "/tmp/claude-0/-home-user-Chas/9f4fa4dd-397c-5002-807f-5dd648a6d983/scratchpad/anaforas"
UA = "Mozilla/5.0 (compatible; research-reader)"
SKIP = {"13", "14", "15", "16", "24", "26", "27"}
def get(url, out=None, tmax=120):
    args = ["curl", "-sL", "--max-time", str(tmax), "-A", UA]
    if out: args += ["-o", out, "-w", "%{http_code}"]
    r = subprocess.run(args + [url], capture_output=True)
    if out: return r.stdout.decode()
    return r.stdout.decode("utf-8", "ignore")
def links(page):
    res = []
    for m in re.finditer(r'<a[^>]+href="/jspui/handle/123456789/(\d+)"[^>]*>(.*?)</a>', page, re.S):
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))).strip()
        if t and t != "Ver ítem": res.append((m.group(1), t))
    seen = set(); out = []
    for h, t in res:
        if h not in seen: seen.add(h); out.append((h, t))
    return out
def walk(handle, label, coll, depth=0, visited=None):
    visited = visited if visited is not None else set()
    if handle in visited or depth > 4: return
    visited.add(handle)
    page = get(f"{BASE}/jspui/handle/123456789/{handle}")
    time.sleep(0.7)
    pdfs = sorted(set(re.findall(r'href="(/jspui/bitstream/123456789/' + handle + r'/[^"]+\.pdf)"', page, re.I)))
    if pdfs:
        d = os.path.join(OUT, coll); os.makedirs(d, exist_ok=True)
        txt = os.path.join(d, f"{handle}.txt")
        if os.path.exists(txt) and os.path.getsize(txt) > 0: return
        parts = []
        for i, p in enumerate(pdfs):
            pdf = os.path.join(d, f"{handle}_{i}.pdf")
            code = get(BASE + p, out=pdf, tmax=600)
            if code == "200":
                r = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True)
                parts.append(r.stdout.decode("utf-8", "ignore"))
            try: os.remove(pdf)
            except OSError: pass
            time.sleep(0.7)
        with open(txt, "w") as f: f.write(f"### {label} | handle {handle} | {BASE}/jspui/handle/123456789/{handle}\n" + "\n".join(parts))
        with open(os.path.join(OUT, "index.tsv"), "a") as f: f.write(f"{coll}\t{handle}\t{label}\t{sum(len(x) for x in parts)}\n")
        return
    body = re.sub(r'<ol class="breadcrumb.*?</ol>', ' ', page, flags=re.S)
    for h, t in links(body):
        if h in SKIP or h in visited: continue
        # evitar subir a la colección madre: solo bajar a hijos cuyo id > 0 y no listados como migas
        walk(h, t, coll, depth + 1, visited)
if __name__ == "__main__":
    for arg in sys.argv[1:]:
        h, coll = arg.split(":", 1)
        print("==", coll, h, flush=True)
        walk(h, coll, coll)
        print("   done", coll, flush=True)
