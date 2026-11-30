# Cálculo de la pre-tasación Camargo 514/518/522 (ver investigacion/2026-11-30_tasacion-camargo-514-522.md).
# Grilla de ajustes de comparables de venta, cuartiles, valor por comparables y por capitalización de renta.
import statistics as st
S=241
# id, sup_usada (homog), precio, factores (ubic, sup, estado, otros)
comps=[
("V1 Gurruchaga 900",200,650000,(-.15,-.03,0,0)),
("V2 Av. Córdoba 4600",188.5,380000,(-.10,-.03,0,0)),
("V3 Rojas 1800",209,690000,(-.05,-.02,-.20,0)),
("V4 Av. Corrientes 5700",201,600000,(-.20,-.03,-.07,0)),
("V5 Av. Corrientes 4700",190,590000,(-.20,-.04,0,0)),
("V6 Pringles 1200 (Lanven)",200,650000,(-.05,-.03,-.18,-.05)),
("V7 Villa Crespo (Newland)",211,581000,(0,-.02,0,0)),
("V8 Darwin 200",378,529000,(.05,.08,0,.05)),
("V9 Av. Córdoba 5200",176,450000,(-.10,-.04,-.20,0)),
("V10 Av. Corrientes 5700 (PB+EP)",290.25,549000,(-.20,.03,0,0)),
("V11 Gurruchaga 1000",135,530000,(-.15,-.10,0,0)),
("V12 Gurruchaga 900 (162 m2)",162,900000,(-.15,-.06,-.15,0)),
]
raw=[];adj=[]
for n,s,p,f in comps:
    u=p/s; k=1+sum(f); a=u*k
    raw.append(u); adj.append(a)
    print(f"{n:34s} {s:7.1f} {p:9,.0f} {u:7,.0f} k={k:.2f} adj={a:7,.0f}")
def q(x):
    x=sorted(x); return st.quantiles(x,n=4,method='inclusive')
print("RAW n",len(raw),"min",min(raw),"max",max(raw),"mean",st.mean(raw),"med",st.median(raw),"sd",st.pstdev(raw),"cv",st.pstdev(raw)/st.mean(raw),"Q",q(raw))
print("ADJ mean",st.mean(adj),"med",st.median(adj),"sd",st.pstdev(adj),"cv",st.pstdev(adj)/st.mean(adj),"Q",q(adj))
adj11=adj[:-1]
print("ADJ sin V12 mean",st.mean(adj11),"med",st.median(adj11),"Q",q(adj11),"sd",st.pstdev(adj11))
# comparables approach
Q1,Q2,Q3=q(adj11)
for lab,u,g in [("piso",Q1,.15),("base",Q2,.10),("techo",Q3,.05)]:
    print("comp",lab,round(u),g,round(u*(1-g)),round(u*(1-g)*S))
# income
for lab,r,c in [("piso",7,.095),("base",9,.08),("techo",12,.07)]:
    R=r*S*12; print("inc",lab,r,c,round(R),round(R/c))

# ---- Versión 2: valuación por componente (PB comercial 100 m2 + planta alta 100 m2 + 41 m2 al 50%) ----
PB=100; UP=100+41*0.5
pb={'piso':2000*0.85,'base':2400*0.90,'techo':2800*0.95}      # USD/m2 cierre locales chicos
up={'piso':1000,'base':1650*0.95,'techo':1900}                 # USD/m2 cierre planta alta
inc_pb={'piso':(9,.095),'base':(12,.08),'techo':(15,.07)}      # USD/m2/mes, tasa
inc_up={'piso':(500,.06),'base':(650,.05),'techo':(800,.045)}  # USD/mes, tasa
for k in ['piso','base','techo']:
    c=pb[k]*PB+up[k]*UP
    i=inc_pb[k][0]*PB*12/inc_pb[k][1]+inc_up[k][0]*12/inc_up[k][1]
    v=.6*c+.4*i; f={'piso':.92,'base':.98,'techo':1.05}[k]
    print(f"v2 {k}: comparables {c:,.0f} renta {i:,.0f} conciliado {v:,.0f} (USD/m2 {v/241:,.0f}) jul-2024 {v*f:,.0f}")
