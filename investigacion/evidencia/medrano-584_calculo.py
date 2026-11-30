# Cálculo de la pre-tasación de Av. Medrano 584 UF 2 (local en PB). Superficie de la UF 2 NO informada: se usa 80 m2 (rango 60-120).
import statistics as st
S=80
comps=[ # nombre, m2 (homog), USD, (ubic, sup, estado/otros)
("M1 Medrano 500 (misma cuadra)",180,440000,(0,.08,0)),
("M2 Av. Medrano 400 (2 plantas)",78,129000,(.05,0,.10)),
("M3 Av. Corrientes 4200 (2 plantas)",155,290000,(-.05,.06,.10)),
("M4 Medrano y Corrientes (193+80 EP)",233,400000,(0,.10,0)),
("M5 Salguero 700",40,79900,(.10,-.08,0)),
("M6 Medrano 800",31,95000,(.05,-.12,0)),
("M7 J. Salguero 500",96,175000,(.10,.02,0)),
("M8 Gascón 600",73,135000,(.10,0,0)),
("M9 Av. Díaz Vélez 4100",58,128000,(.05,-.03,0)),
("M10 Lambaré 1000",56,184800,(.10,-.03,0)),
("M11 Lavalle 4000 (a estrenar)",60,192000,(.10,-.03,-.15)),
]
raw=[];adj=[]
for n,s,p,f in comps:
    u=p/s;k=1+sum(f);raw.append(u);adj.append(u*k);print(f"{n:38s}{s:6.0f}{p:9,.0f}{u:7,.0f} k={k:.2f} adj={u*k:7,.0f}")
q=lambda x: st.quantiles(sorted(x),n=4,method='inclusive')
print("raw med",round(st.median(raw)),"cv",round(st.pstdev(raw)/st.mean(raw),2),"Q",[round(v) for v in q(raw)])
Q1,Q2,Q3=q(adj); print("adj Q",round(Q1),round(Q2),round(Q3),"cv",round(st.pstdev(adj)/st.mean(adj),2))
comp={'piso':Q1*.85*S,'base':Q2*.90*S,'techo':Q3*.95*S}
inc={'piso':12*S*12/.095,'base':15*S*12/.08,'techo':20*S*12/.07}  # renta USD/m2/mes 12/15/20; tasas 9,5/8/7 %
for k in comp:
    v=.6*comp[k]+.4*inc[k]; f={'piso':.92,'base':.98,'techo':1.05}[k]
    print(f"{k}: comp {comp[k]:,.0f} renta {inc[k]:,.0f} conciliado {v:,.0f} USD/m2 {v/S:,.0f} jul24 {v*f:,.0f}")
rents=[3500/140,12000000/1625/385,12000000/1625/456,2300000/1625/105,1350000/1625/30,1100000/1625/60]
print("rentas",[round(r,1) for r in rents],"med",round(st.median(rents),1))
