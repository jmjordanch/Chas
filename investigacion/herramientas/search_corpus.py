#!/usr/bin/env python3
import re, os, sys, glob
ROOT = "/tmp/claude-0/-home-user-Chas/9f4fa4dd-397c-5002-807f-5dd648a6d983/scratchpad/anaforas"
TERMS = {
 "Jordán": r"\bJ[o0]rd[aáà]n\b",
 "Beruti": r"\bBerr?ut+i\b",
 "Larrazábal": r"Larraz[aá]bal",
 "Lacarra": r"\bLacarra\b",
 "Avelino Balcarce": r"Avelino\s+(?:Gonz[aá]lez\s+)?Balcarce|Balcarce,?\s+(?:D\.\s*)?Avelino",
 "Mariano Balcarce": r"Mariano\s+Balcarce",
 "Martínez Fontes": r"Mart[ií]nez\s+Fontes|M\.\s*Fontes",
 "Ramón Lista": r"Ram[oó]n\s+Lista",
 "Somalo": r"\bS[oó]malo\b",
 "Adolfo Conde": r"Adolfo\s+Conde",
 "Zorrilla": r"\b[ZS]orrilla\b",
 "Sarratea (Josefa)": r"Josef[ai]n?a\s+Sarratea|Sarratea\s+de\s+Jord",
 "Catalinas": r"Catalinas",
 "Corvalán (Rafael/Jorge)": r"(?:Rafael|Jorge)\s+(?:J\.\s*)?Corval[aá]n",
 "Enrique Lafuente": r"Enrique\s+(?:de\s+)?La\s?[Ff]uente",
 "lomo negro": r"lomos?[\s-]+negros?",
 "Mariño": r"Mari[ñn]o\b",
 "Juan Araujo": r"Juan\s+Araujo",
 "Bonifacio Salvadores": r"Bonifacio\s+Salvadores",
 "Enrique Martínez": r"(?:Gral\.?|General|general|brigadier|D\.)\s+(?:D\.\s+)?Enrique\s+Mart[ií]nez|Enrique\s+Mart[ií]nez",
 "mayordomo": r"[Mm]ayordomo",
 "pulpería+unitarios": r"pulper[ií]a[^.]{0,200}unitari|unitari[^.]{0,200}pulper[ií]a",
 "Ayudante Mayor (Jordán)": r"[Aa]yudante\s+[Mm]ayor[^.]{0,80}J[o0]rd[aá]n|J[o0]rd[aá]n[^.]{0,80}[Aa]yudante\s+[Mm]ayor",
}
only = set(sys.argv[1:])
for name, pat in TERMS.items():
    if only and name not in only: continue
    rx = re.compile(pat)
    hits = []
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "*.txt"))):
        t = open(f, encoding="utf-8", errors="ignore").read()
        head = t.split("\n", 1)[0]
        flat = re.sub(r"\s+", " ", t)
        for m in rx.finditer(flat):
            hits.append((head, flat[max(0, m.start()-220): m.end()+220]))
    print(f"\n######## {name}: {len(hits)}")
    for head, ctx in hits[:60]:
        print("  ", head.replace("### ", "")[:110]); print("      …", ctx, "…")
