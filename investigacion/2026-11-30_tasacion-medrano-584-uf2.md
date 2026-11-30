# Estimación de valor de mercado: Av. Medrano 584, UF 2, Almagro (CABA)

**Fecha del informe:** 30 de noviembre de 2026
**Objeto:** unidad funcional 2 del edificio de Av. Medrano 580/582/584. Se supone que es el **local de planta baja de Medrano 584**.
**Fin:** calibrar un reclamo judicial. Es una **pre-tasación de escritorio**: no hubo inspección, ni plano, ni título. **No se conoce la superficie de la UF 2.** En sede judicial la tiene que firmar un martillero o perito tasador matriculado.

Mismo método que el informe de Camargo 514/518/522 (`investigacion/2026-11-30_tasacion-camargo-514-522.md`). La versión breve en PDF está en `investigacion/2026-11-30_tasacion-medrano-584-uf2_informe.pdf`.

---

## 0. Límites

- **Portales.** Los portales inmobiliarios están bloqueados en este entorno. Los avisos se tomaron del índice del buscador web. Antes de presentarlos, hay que abrir cada link y guardarlo con fecha.
- **Superficie desconocida.** El catastro informa la parcela y el edificio, **no la superficie de cada UF**. Supuse **~80 m²** (rango 60–120 m²) a partir del frente y la profundidad típica de los locales del edificio. El resultado se da también en **USD/m²** para poder recalcularlo.
- **Tipo de cambio.** BNA vendedor $1.625 (27/11/2026) y $951,50 (31/07/2024).

---

## 1. ¿Medrano 584 está o estuvo publicado?

**No encontré ningún aviso de venta ni de alquiler** de Medrano 580, 582 o 584 en los últimos 24 meses. Es una búsqueda indirecta, a través del buscador.

Directorios comerciales y la web de la marca ubican en **Medrano 584** un local de **Mirta Armesto / Misia Pancha** ([Sucursales24](https://www.sucursales24.com.ar/caba-capital-federal/mirta-armesto/medrano-584-9/)). Es la misma cadena que ocupa Camargo 522. Las fotos oficiales de 2006 y 2010 muestran el cartel "Misia Pancha" en el local de la derecha del edificio.

---

## 2. Verificación con fuentes oficiales del GCBA

Consultas del 30/11/2026. Las respuestas JSON están en `investigacion/evidencia/medrano-584/gcba-api/`.

| Dato | Valor oficial |
|---|---|
| Dirección normalizada | MEDRANO AV. 584, CABA. Puertas oficiales **580, 582 y 584** (DGROC, 09/10/2026) |
| SMP / partida matriz | **017-080-001P** / **178515** |
| Barrio / comuna / CP | Almagro / Comuna 5 / C1179AAJ |
| Ubicación | Av. Medrano 501-600, lado oeste, **a 55,2 m de la esquina con Av. Corrientes**, junto a la estación **Almagro–Medrano de la línea B** |
| Terreno | **412 m²**: frente **12,50 m**, fondo **32,96 m** (la geometría oficial da 412,5 m²) |
| Edificio | **Planta baja + 8 pisos**, **2.629 m² cubiertos**, sin subsuelo (AGIP 2008) |
| Régimen | Propiedad horizontal, **32 unidades funcionales** |
| Código Urbanístico | Altura máxima **17,2 m**, plano límite 24,2 m; superficie edificable por planta 352,7 m². Sin catalogación |
| Afectaciones / obras | Ninguna |
| Linderos | Medrano 570 (PB+8, 34 UF); Corrientes 4012 (PB+6) y Corrientes 4018 (PB+15) |

**Fotos oficiales de fachada (USIG):**

![2010](evidencia/medrano-584/fachada_GCBA_2010-06-09.jpg)
*09/06/2010, DG Planeamiento Urbano.*

![2006](evidencia/medrano-584/fachada_GCBA_2006-11-28.jpg)
*28/11/2006, GCBA.*

![1997](evidencia/medrano-584/fachada_GCBA_1997-04-30_Catrelsa.jpg)
*30/04/1997, Catrelsa.*

Lo que muestran:
- **El edificio:** de departamentos, de ladrillo visto, de los años 1960–70, con balcones.
- **La planta baja:** revestida en piedra, con **dos locales a los lados de la entrada central** (Medrano 582). El **local de la derecha (584)** es "Misia Pancha" en 2006 y 2010; el de la izquierda era una mercería.
- **El estado en 2010:** bueno. En 1997 se ve un cartel de alquiler de Migliorisi en un departamento del primer piso.

**Mapa Interactivo de Buenos Aires** (captura del 30/11/2026):

![Mapa](evidencia/medrano-584/mapa-interactivo-GCBA_captura_2026-11-30.png)

**Croquis** (hecho con la geometría oficial de parcelas; no es el croquis oficial de Planeamiento, que se baja de `http://www.ssplan.buenosaires.gov.ar/croquis_parcela/imagenes/7/98/017-080-001p_0000171798.pdf`):

![Croquis](evidencia/medrano-584/croquis-parcela_17-080-001P.png)

**Street View: falta la captura actual.** Link con la cámara mirando la fachada: `https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=-34.603662,-58.421100&heading=276&pitch=5&fov=80`

**Superficie supuesta de la UF 2.** El frente total es de 12,5 m, menos unos 2,5–3 m de entrada, así que cada local tiene unos 4,5–5 m de frente. Con 15–20 m de fondo, da **~80 m²** (rango 60–120 m²).

---

## 3. Comparables de venta (locales en Almagro, alrededor de Medrano y Corrientes)

| # | Dirección | m² | USD publicado | USD/m² | Nota | Link |
|---|---|---|---|---|---|---|
| M1 | **Av. Medrano 500 (misma cuadra)** | 180 | 440.000 | 2.444 | 45 años | [Zonaprop 50637628](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-local-en-venta-en-almagro-50637628.html) |
| M2 | Av. Medrano 400 | 78 | 129.000 | 1.654 | 2 plantas | [Argenprop 20360852](https://www.argenprop.com/local-en-venta-en-almagro--20360852) |
| M3 | Av. Corrientes 4200 | 155 | 290.000 | 1.871 | 2 plantas | [Argenprop 19998892](https://www.argenprop.com/local-en-venta-en-almagro--19998892) |
| M4 | Av. Medrano 600 y Corrientes | 193 + 80 de entrepiso | 400.000 | 2.073 (1.717 homog.) | ~500 días publicado | [Zonaprop 56686609](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-venta-local-av-medrano-y-av-corrientes-almagro-56686609.html) |
| M5 | Salguero 700 | 40 | 79.900 | 1.998 | Con renta hasta abril de 2027 | [Zonaprop 58511073](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-salguero-700-local-40-m-sup2--a-m-de-av-medrano-y-av-58511073.html) |
| M6 | Av. Medrano 800 | 31 | 95.000 | 3.065 | | [Argenprop 8953975](https://www.argenprop.com/local-en-venta-en-almagro--8953975) |
| M7 | Jerónimo Salguero 500 | 96 | 175.000 | 1.823 | 60 años | [Argenprop 8004566](https://www.argenprop.com/local-en-venta-en-almagro--8004566) |
| M8 | Gascón 600 | 73 | 135.000 | 1.849 | 40 años | [Argenprop 16238611](https://www.argenprop.com/local-en-venta-en-almagro--16238611) |
| M9 | Av. Díaz Vélez 4100 | 58 | 128.000 | 2.207 | | [Argenprop *(listado)*](https://www.argenprop.com/locales/venta/almagro) |
| M10 | Lambaré 1000 | 56 | 184.800 | 3.300 | | [Mudafy 942383](https://mudafy.com.ar/comercios/lambare-1000-comercio-en-venta-942383) |
| M11 | Lavalle 4000 | 60 | 192.000 | 3.200 | A estrenar | [Mudafy 702880](https://mudafy.com.ar/comercio/lavalle-al-4000-local-comercio-en-venta-702880) |

**Descartados:**
- Av. Corrientes 3900 entre Salguero y Medrano, 193 m² a USD 1.300.000 (≈ USD 6.700/m², atípico) ([Zonaprop 52814114](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-av-corrientes-3900-e-salguero-y-av-medrano-local-193-52814114.html)).
- Locales muy chicos: Medrano 500, 20 m² a USD 160.000; Medrano 800, 22 m² a USD 150.000.
- Medrano y Corrientes, 300 m² en 4 plantas (precio no encontrado) ([Zonaprop 59337066](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-gran-local-en-medrano-y-corrientes-de-4-plantas-y-300-59337066.html)).

**Dispersión de precios publicados:** mediana USD 1.998/m², Q1 1.836, Q3 2.754, coeficiente de variación 26%.

**Ajustes.** El sujeto es un local de ~80 m² en una sola planta, sobre Av. Medrano y a 55 m de Corrientes. Respecto de él:
- **Ubicación:** calles laterales +10%; Medrano 400 y 800 y Díaz Vélez +5%; Corrientes −5%; misma cuadra 0.
- **Superficie:** los comparables de 150 a 233 m² se ajustan +6% a +10%; los de 31 a 40 m², −8% a −12%.
- **Dos plantas:** +10%.
- **A estrenar:** −15%.

El USD/m² ajustado da **Q1 2.036, mediana 2.077 y Q3 2.745** (coeficiente de variación 21%). El cálculo está en `investigacion/evidencia/medrano-584_calculo.py`.

**Brecha entre publicación y cierre:** 10% en la base, 15% en el piso y 5% en el techo. Mudafy informa que los comercios en CABA cierran en mediana 8,4% por debajo de lo publicado.

## 4. Comparables de alquiler

| # | Dirección | m² | Precio | USD/m²/mes | Link |
|---|---|---|---|---|---|
| A1 | Av. Corrientes 3911 | 140 | USD 3.500 + expensas | 25,0 | [Argenprop 17835850](https://www.argenprop.com/local-en-alquiler-en-almagro--17835850) |
| A2 | Av. Corrientes 4000 (esquina Medrano) | 385 | $12.000.000 | 19,2 | [Argenprop 18464269](https://www.argenprop.com/local-en-alquiler-en-almagro--18464269) |
| A3 | Av. Medrano 100 | 456 | $12.000.000 + $477.000 | 16,2 | [Argenprop 18463053](https://www.argenprop.com/local-en-alquiler-en-almagro--18463053) |
| A4 | Av. Medrano 167 | 105 cub. | $2.300.000 + $250.000 (verificar que sea alquiler) | 13,5 | [Zonaprop 59670472](https://www.zonaprop.com.ar/propiedades/clasificado/alcllcin-alquiler-local-av-medrano-y-diaz-velez-almagro-59670472.html) |
| A5 | Av. Medrano 100 | 30 | $1.350.000 + $210.000 | 27,7 | [Argenprop 19888203](https://www.argenprop.com/local-en-alquiler-en-almagro--19888203) |
| A6 | Sarmiento 4000 | 60 | $1.100.000 + $130.000 | 11,3 | [Argenprop *(listado)*](https://www.argenprop.com/locales/alquiler/almagro/pesos-desde-350000) |

La mediana es de USD 17,7/m²/mes. Para el sujeto (~80 m² sobre Medrano, no sobre Corrientes) tomo **USD 15/m² de base, con rango de 12 a 20**.

La ocupación de locales en el eje Corrientes y Medrano es del **91,5%** (IDECBA, 2º cuatrimestre de 2026), mejor que el promedio de CABA, de 89,3% ([Pura Ciudad](https://www.puraciudad.com.ar/la-ocupacion-de-locales-comerciales-cayo-en-la-ciudad-y-alcanzo-su-nivel-mas-bajo-desde-2022/)).

## 5. Valor estimado hoy (UF 2, supuesto de 80 m²)

| | Comparables (60%) | Renta (40%) | **Conciliado** | USD/m² | ARS (BNA $1.625) |
|---|---|---|---|---|---|
| Piso | 138.400 (USD 2.036/m² − 15%) | 121.300 (USD 12/m² al 9,5%) | **USD 130.000** | 1.645 | ≈ $211 M |
| **Base** | 149.500 (USD 2.077/m² − 10%) | 180.000 (USD 15/m² al 8%) | **USD 160.000** | **2.000** | ≈ $260 M |
| Techo | 208.600 (USD 2.745/m² − 5%) | 274.300 (USD 20/m² al 7%) | **USD 235.000** | 2.940 | ≈ $382 M |

**Para otra superficie, el valor base es ≈ USD 2.000 × m²**: 60 m² ≈ USD 120.000; 100 m² ≈ USD 200.000; 120 m² ≈ USD 235.000.

## 6. Valor a julio de 2024

Los factores son los mismos que en Camargo:
- **Index Zonaprop** (precio publicado de departamentos en CABA): julio 2024 equivale a 0,917 de hoy.
- **Índice M² Real** (precio de cierre): 0,96 a 1,02.
- Corrección por el deterioro del mercado comercial desde 2024.

| | Hoy | Factor | **Julio 2024** | ARS (BNA $951,50) |
|---|---|---|---|---|
| Piso | 131.600 | 0,92 | **USD 120.000** | ≈ $114 M |
| Base | 161.700 | 0,98 | **USD 158.000** | ≈ $150 M |
| Techo | 234.900 | 1,05 | **USD 245.000** | ≈ $233 M |

## 7. Supuestos y sensibilidad

| Supuesto | Alternativa | Impacto en la base |
|---|---|---|
| UF 2 de ~80 m² | Otra superficie | Proporcional (≈ USD 2.000/m²) |
| La UF 2 es el local de Medrano 584 | Es el de Medrano 580, o incluye sótano o entrepiso | Revisar superficie; sótano y entrepiso al 50% |
| Libre de ocupantes | Alquilado a renta de mercado (probable: Misia Pancha) | −5% a −10% |
| | Alquilado a renta baja con contrato largo | −10% a −15% |
| Estado interior bueno | Malo, hay que reciclar | −10% a −20% |
| Frente de ~4,5–5 m | Frente mayor, o fondo corto con planta más comercial | +5% a +10% |
| Expensas normales | Expensas altas para el local | −3% a −5% |

## 8. Confianza y qué la mejora

**Confianza: media-baja**, por la superficie desconocida. Con la superficie real queda en **±20%**.

**El dato que más la mejora es la superficie y la descripción de la UF 2**: figuran en el título, en el reglamento de copropiedad o en la boleta de ABL de la unidad. Le siguen el contrato de alquiler y la captura actual de Street View.

---

## Valor de referencia del local (resumen)

> ### **USD 160.000: local UF 2, Av. Medrano 584 (supuesto de ~80 m²)**
> Rango: USD 130.000 a 235.000. Julio 2024: USD 158.000 (rango USD 120.000 a 245.000).
>
> <sub>Valor del m² de local: **USD 2.000/m²** de cierre (método mixto). USD 1.870/m² por comparables, USD 2.250/m² por renta, USD 2.077/m² publicado (mediana ajustada). Julio 2024: ≈ USD 1.960/m².</sub>
