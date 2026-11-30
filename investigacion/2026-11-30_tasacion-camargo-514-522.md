# Estimación de valor de mercado: Camargo 514 / 518 / 522, Villa Crespo (CABA)

**Fecha del informe:** 30 de noviembre de 2026
**Objeto:** PH con dos locales comerciales, 241 m² cubiertos según catastro.
**Fin:** calibrar un reclamo judicial. Es una **pre-tasación de escritorio**: no hubo inspección, ni plano, ni título. En sede judicial la tiene que firmar un martillero o perito tasador matriculado.

> **Versión 2 (30/11/2026, tarde).** Incorpora la verificación con fuentes oficiales del GCBA (catastro, Código Urbanístico, fotos de fachada y Mapa Interactivo; sección 1-bis). El catastro mostró que **el terreno tiene 100 m² y el edificio es planta baja más un piso**, así que sólo unos 100 m² pueden ser locales a la calle. **Los valores de las secciones 4 y 5 se recalcularon y reemplazan a los de la versión 1**, que quedan al pie como referencia. Las secciones 2 y 3 (comparables) no cambian.

---

## 0. Cómo se hizo y límites que hay que conocer antes de usar los números

1. **No pude abrir los portales directamente.** El entorno de trabajo bloquea por red a Zonaprop, Argenprop, Mercado Libre y Properati, y el pedido para habilitarlos fue rechazado. Todos los datos de avisos salen del **índice del buscador web**, que lee esas páginas. Consecuencias:
   - Cada comparable tiene su link, pero **antes de presentarlo hay que abrirlo** y guardar captura o PDF con fecha. Los avisos se dan de baja o cambian de precio.
   - En algunos casos el buscador sólo devolvió la **página de listado** (resultados de búsqueda del portal) y no la ficha individual. Lo marco como *(listado)* en la tabla.
   - **La fecha de publicación casi nunca es visible en el índice.** Cuando aparece, la consigno. Si no, pongo "s/d".
2. **No inventé ningún precio.** Si un dato no apareció, dice "no encontrado".
3. **Moneda:** las ventas se publican en USD. Los alquileres en pesos los convertí al **dólar oficial Banco Nación, vendedor, cierre del 27/11/2026: $1.625** ([Ámbito](https://www.ambito.com/finanzas/dolar-hoy-cuanto-cerro-este-viernes-27-noviembre-n6350151)). Para julio de 2024 uso **BNA vendedor 31/07/2024: $951,50** ([Dólar Histórico](https://dolarhistorico.com/dolar-banco-nacion/cotizacion/31-julio-2024)). MEP de referencia: unos $1.660 (nov-2026) y $1.293 (jul-2024).

---

## 1. Primero: ¿Camargo 514, 518 o 522 está o estuvo publicado?

**Resultado: no encontré ningún aviso de venta ni de alquiler de Camargo 514, 518 o 522** en lo que indexa el buscador de Zonaprop, Argenprop, Mercado Libre, Properati, Buscainmueble ni inmobiliarias sueltas, ni hoy ni en los últimos 24 meses. **Como no pude entrar a los portales, este negativo es más débil que una búsqueda manual.** Ver la sección 7 para cómo cerrarlo.

Lo que **sí** apareció, y es relevante para la tasación:

| Número | Qué aparece | Fuente | Fecha |
|---|---|---|---|
| 514 | Club o boliche "Templo Enfermo", Camargo 514 | [Resident Advisor, listado de clubes](https://es.ra.co/clubs/ar/all) | s/d |
| 514 | Un contribuyente individual con domicilio fiscal en Camargo 514 (no transcribo datos personales) | Cuit Online | s/d |
| 518 | "Leather-soft", fabricación de ropa de cuero | [argentino.com.ar](https://www.argentino.com.ar/siciliano-cueros-F1207C90E1CD242) | directorio viejo |
| 518 | Óptica "H&L", CP C1414AHL | [near-place](http://ar.near-place.com/optica-hl-camargo-518) | s/d |
| 518 | Local "Infinit" | [Tiendeo](https://www.tiendeo.com.ar/Tiendas/buenos-aires/infinit-camargo/56638) | s/d |
| 522 | Local **Misia Pancha** (grupo Armesto), lunes a sábado de 9 a 20 | [Sucursales24](https://www.sucursales24.com.ar/caba-capital-federal/mirta-armesto/camargo-522-8/) y [página de locales de Armesto](https://www.armesto.com.ar/content/locales) | figura en la web de la marca |

**Lectura:** los tres números tuvieron uso comercial efectivo. El 522 figura hoy en la web oficial de una cadena de indumentaria. Por eso **es razonable suponer que al menos un local está ocupado, probablemente por un inquilino**, aunque no se puede descartar que el ocupante sea el dueño. Esto pesa en el supuesto de ocupación de la sección 5.

**Ubicación:** dos avisos de terceros sitúan **Camargo al 500 entre Malabia y Av. Scalabrini Ortiz, a una cuadra de Av. Corrientes y del subte B** ([Brick](https://www.brick.com.ar/ficha/1025678), [Filippo Propiedades](https://www.filippopropiedades.com.ar/p/7658416-Departamento-en-Venta-en-Villa-Crespo-Camargo-al-500-(Scalabrini-Ortiz-y-Malabia))). Es una **calle secundaria** dentro de la zona comercial y de outlets de Villa Crespo, no una avenida. Que la propiedad ocupe tres números (514 a 522) sugiere un lote de mitad de cuadra con frente propio, **no esquina**. *(Confirmado con datos oficiales en la sección 1-bis.)*

---

## 1-bis. Verificación con fuentes oficiales del GCBA

Consultas hechas el 30/11/2026 a los servicios públicos de la Ciudad: normalizador y geocodificador USIG, API de catastro y Código Urbanístico (EPOK, la que usa Ciudad 3D), fotos de fachada de USIG y Mapa Interactivo de Buenos Aires. Las respuestas originales en JSON quedaron guardadas en `investigacion/evidencia/camargo-514-522/gcba-api/`.

### Identificación de la parcela

| Dato | Valor oficial | Fuente |
|---|---|---|
| Direcciones | Camargo 514, 518 y 522: **las tres son puertas oficiales de la misma parcela** | Catastro EPOK, puertas DGROC, actualización 09/10/2026 |
| Sección-manzana-parcela (SMP) | **047-153-014** | USIG `geocoder/2.2/smp` y catastro EPOK |
| Partida matriz (ABL/AGIP) | **225810** | Ídem |
| Barrio / comuna | Villa Crespo / Comuna 15 | USIG `datos_utiles` |
| Código postal | C1414AHL | USIG `datos_utiles` |
| Tramo / esquina más cercana | Camargo 501-600. **A 33,0 m de la esquina con Av. Scalabrini Ortiz** | USIG `reversegeocoding` |
| Coordenadas (WGS84) | −34.600418, −58.440246 | USIG `normalizar` |
| Esquina | **No.** La esquina es la parcela lindera 047-153-013 (Camargo 502 / Scalabrini Ortiz 192) | Catastro EPOK |

### Datos físicos y de propiedad

| Dato | Valor | Comentario |
|---|---|---|
| **Superficie del terreno** | **100,00 m²** (la geometría oficial da 99,9 m²) | Lote chico y poco profundo |
| **Frente** | **9,91 m** | Bueno para dos locales de unos 4 m de vidriera cada uno, más la puerta de acceso a la planta alta |
| **Fondo** | **10,09 m** | Muy poco profundo: cada local tiene a lo sumo unos 10 m de fondo |
| **Superficie cubierta** | **241,00 m²** (dato AGIP 2008) | Coincide con el dato que trajiste |
| Pisos | **Planta baja + 1 piso alto**, sin subsuelo | |
| Régimen | **Propiedad horizontal: Sí, 2 unidades funcionales** | |
| Obras registradas / iniciadas / certificado urbanístico | Ninguno en el sistema | `cur3d/obras` vacío |
| Afectaciones (riesgo hídrico, ensanche, apertura, LEP) | Ninguna | `cur3d/afectaciones` |

**Consecuencia clave:** como el terreno tiene 100 m² y hay sólo dos plantas, **la planta baja comercial no puede superar unos 100 m²**. Los otros ~141 m² están en planta alta: unos 100 m² del primer piso y **~41 m² sin explicar** (puede ser un entrepiso en los locales, que es común en edificios antiguos de techos altos, una construcción en la azotea o un criterio de cómputo de AGIP). La versión 1 de este informe había valuado los 241 m² como superficie de local, y eso sobreestimaba el valor.

### Normativa urbanística (Código Urbanístico)

| Dato | Valor | Fuente |
|---|---|---|
| Altura máxima | **22,8 m**, con plano límite de 29,8 m (USAA, Unidad de Sustentabilidad de Altura Alta) | `cur3d/seccion_edificabilidad` |
| Superficie edificable por planta | 99,85 m² | Ídem |
| Catalogación patrimonial | **No catalogado**. Por ser anterior a 1941 está alcanzado por la Ley 3056; la CAAP lo evaluó y figura **"DESESTIMADO"** (estado "NOTA CAAP") | Ídem |
| Enrase | No | `cur3d/parcelas_plausibles_a_enrase` |
| Linderos | 047-153-015 (Camargo 524): **PB + 9 pisos, 17 UF**. 047-153-013: esquina, PB + 1. 047-153-012: Scalabrini Ortiz 178 | Catastro EPOK |

**Valor del terreno como piso de control.** Con 22,8 m de altura, el lote admite un edificio de unos 7 a 8 niveles. Pero un terreno de 100 m² con 10 m de fondo rinde poco: escalera y ascensor se llevan buena parte de cada planta.
- Mudafy informa una mediana de **USD 2.511/m² de terreno** para lotes en venta en Villa Crespo, con cierre unos 3,6% más abajo ([Mudafy terrenos VC](https://mudafy.com.ar/venta/terrenos/caba-villa-crespo)). Eso daría unos USD 242.000 para 100 m².
- Por lo chico y poco eficiente del lote (−30% a −40%) y descontando la demolición (≈ USD 15.000 a 20.000), el **valor como terreno queda en unos USD 130.000 a 155.000**.
- Es bastante menos que el valor del inmueble en uso (sección 4), así que **no condiciona la tasación**. Sólo funciona como piso absoluto.

### Fotos oficiales de fachada (USIG / GCBA)

El servicio de fotos de parcelas de la Ciudad tiene dos tomas oficiales de la SMP 047-153-014.

**Foto 1: 03/05/2007 (proveedor GCBA)**

![Fachada Camargo 514-522, foto oficial GCBA 03/05/2007](evidencia/camargo-514-522/fachada_GCBA_2007-05-03.jpg)

**Foto 2: 22/10/1997 (proveedor Catrelsa, relevamiento catastral)**

![Fachada Camargo 514-522, foto oficial 22/10/1997](evidencia/camargo-514-522/fachada_GCBA_1997-10-22_Catrelsa.jpg)

Lo que muestran las fotos:
- **Edificio de dos plantas** con fachada de estilo italianizante de principios del siglo XX: molduras sobre las ventanas, balcón corrido con balaustrada y pilastras. Es coherente con un edificio anterior a 1941, como indica la Ley 3056.
- **Planta baja:** a la izquierda, una **puerta de madera alta de dos hojas**, probablemente el acceso independiente a la planta alta. A continuación hay **dos vidrieras comerciales con un frente continuo**.
- **En 2007 el local exhibe el cartel "Leather Soft"**. Eso confirma el dato de directorio que asociaba ese comercio a Camargo 518 (sección 1). En 1997 había otro comercio, con un cartel parcialmente legible ("EL ARTE").
- **Planta alta:** tres aberturas tipo balcón francés que dan al balcón corrido. Es el aspecto típico de una **vivienda** sobre los locales, no de un salón comercial.
- **Estado de conservación en 2007:** fachada con desgaste, pintura descascarada y revoques manchados. **Estado regular**, sin daños estructurales visibles. **Son fotos de hace 19 y 29 años: no prueban el estado actual.**

**Atribución:** fotos del servicio de fotos de parcelas USIG del Gobierno de la Ciudad de Buenos Aires (proveedores GCBA y Catrelsa). Para bajarlas: `https://fotos.usig.buenosaires.gob.ar/getFoto?smp=047-153-014&i=0` y `&i=1`.

### Mapa Interactivo de Buenos Aires (captura del 30/11/2026)

![Captura Mapa Interactivo GCBA, Camargo 514](evidencia/camargo-514-522/mapa-interactivo-GCBA_captura_2026-11-30.png)

La captura ubica la dirección sobre Camargo al 500, entre Malabia y Av. Scalabrini Ortiz, cerca de la esquina con Scalabrini, a **unos 150 a 200 m de la estación Malabia – Osvaldo Pugliese de la línea B** sobre Av. Corrientes. Cartografía USIG (GCBA) © OpenStreetMap (ODbL). Para verla: [mapa.buenosaires.gob.ar](https://mapa.buenosaires.gob.ar/), buscando "Camargo 514".

### Croquis de la parcela con sus linderas

![Croquis parcela 047-153-014](evidencia/camargo-514-522/croquis-parcela_47-153-014.png)

Lo dibujé a partir de la geometría oficial del catastro (EPOK, actualización 07/10/2026). **No es el croquis oficial de la Secretaría de Planeamiento**: ese PDF existe, pero su servidor sólo lo entrega por HTTP plano, que este entorno no permite. Se baja a mano desde `http://www.ssplan.buenosaires.gov.ar/croquis_parcela/imagenes/4/04/047-153-014_0000129404.pdf`. También hay un plano índice de la manzana en `http://ssplan.buenosaires.gob.ar/planos_indices/imagenes/pi/SECCION047/PI-047-153-V1.pdf`.

### Google Street View, octubre de 2025 (captura aportada por el solicitante)

![Street View octubre 2025, Camargo 514-522](evidencia/camargo-514-522/streetview_2025-10_aportada.jpg)

*Imagen © Google (Street View, "Fecha de la imagen: oct 2025"). La aportó el solicitante el 30/11/2026, porque desde este entorno no se puede usar la API de Street View.*

Lo que muestra:
- **Los dos locales funcionan.** A la izquierda hay una **óptica** (cartel azul), coherente con la óptica H&L registrada en Camargo 518. A la derecha está **Misia Pancha**, con maniquíes y la numeración **"520-522"** en el vidrio.
- **Puerta independiente** a la izquierda (Camargo 514), que da acceso a las plantas altas.
- **Primer piso habitado:** cortinas, persianas, plantas y aires acondicionados.
- **Tercer nivel sobre la cornisa**, con ventanas y aires acondicionados, que **no aparece en la foto de 1997**. El catastro (AGIP 2008) registra sólo planta baja y un piso. Puede explicar los ~41 m² extra o ser una **ampliación posterior no empadronada**: hay que verificarlo con el plano registrado y la ABL de la partida 225810.
- **Fachada pintada y mantenida.** Estado aparente regular a bueno, mejor que en 2007.

**Consecuencia:** el inmueble está ocupado y lo más probable es que esté **alquilado**. Aplica el escenario "con inquilino" de la sección 6: −5% a −10% si la renta es de mercado. El riesgo de "estado malo" baja.

---

## 2. Comparables de VENTA (locales comerciales)

Criterio: locales en Villa Crespo o sobre el eje Corrientes y Córdoba del barrio, de 135 a 440 m², con prioridad para 150 a 350 m². No incluí viviendas.

| # | Dirección | Sup. (m²) | Precio publicado (USD) | USD/m² | Datos del aviso | Fecha | Link |
|---|---|---|---|---|---|---|---|
| V1 | Gurruchaga 900 | ~200 tot. | 650.000 | 3.250 | Local a la calle, con renta (Sedani Prop.) | s/d | [Argenprop 12899010](https://www.argenprop.com/local-en-venta-en-villa-crespo--12899010) |
| V2 | Av. Córdoba 4600 | 220 tot. (156 PB + 8 EP + 57 SS) | 380.000 | 1.727 tot. / **2.016 homog.** | Frente 5 m, vidriera de 2 paños | ≈ago-2023 (el buscador indica ~1.231 días) | [Argenprop 13371341](https://www.argenprop.com/local-en-venta-en-villa-crespo-1-ambiente--13371341) |
| V3 | Rojas 1800 | 209 | 690.000 | 3.301 | A estrenar | s/d | [Argenprop 18407591](https://www.argenprop.com/local-en-venta-en-villa-crespo--18407591) |
| V4 | Av. Corrientes 5700 | 201 | 600.000 | 2.985 | 20 años, 4 baños. En Mercado Libre aparece un aviso de 200 m² en la misma altura a USD 550.000, posiblemente el mismo local rebajado ([listado ML](https://listado.mercadolibre.com.ar/villa-crespo-locales)) | s/d | [Buscainmueble 14933913](https://www.buscainmueble.com/local-en-venta-en-villa-crespo--14933913) |
| V5 | Av. Corrientes 4700 | 190 tot., 2 plantas | 590.000 | 3.105 | 60 años, **con renta de USD 3.500/mes** según aviso de Promi Prop. | s/d | [Argenprop *(listado)*](https://www.argenprop.com/locales/venta/villa-crespo) y [Zonaprop *(listado)*](https://www.zonaprop.com.ar/locales-comerciales-villa-crespo-150-300-m2.html) |
| V6 | Pringles 1200 (Lanven) | 200 | 650.000 | 3.250 | 2 años, vidriera de ~15 m, con renta, apto gastronomía | s/d | [Lanven](https://lanven.com.ar/propiedades/venta-local-comercial-villa-crespo/) |
| V7 | Villa Crespo, dirección no visible (Newland) | 211 | 581.000 | 2.754 | 1 baño | **4-nov-2025** | [Properati *(listado)*](https://www.properati.com.ar/s/villa-crespo/local/venta) |
| V8 | Darwin 200 | 378 tot. | 529.000 | 1.399 | 60 años. Taller mecánico con fosas y deptos arriba (uso mixto) | s/d | [Argenprop 19486812](https://www.argenprop.com/local-en-venta-en-villa-crespo--19486812) |
| V9 | Av. Córdoba 5200 | 176 | 450.000 | 2.557 | A estrenar, entre Uriarte y Godoy Cruz | s/d | [Argenprop *(listado)*](https://www.argenprop.com/locales/venta/villa-crespo-o-villa-riachuelo) |
| V10 | Av. Corrientes 5700 | 440 tot. (PB 200,67 + EP 179,16) | 549.000 | 1.248 tot. / **1.891 homog.** | Apto gastronómico | s/d | [Mudafy 691262](https://mudafy.com.ar/comercio/av-corrientes-5700-comercio-en-venta-691262) |
| V11 | Gurruchaga 1000 | 135 tot. | 530.000 | 3.926 | Zona outlet | s/d | [Argenprop 17404817](https://www.argenprop.com/local-en-venta-en-villa-crespo--17404817) |
| V12 | Gurruchaga 900 | 162 | 900.000 | 5.556 | 5 años, alquilado. **Outlier** | s/d | [Buscainmueble 11526302](https://www.buscainmueble.com/local-en-venta-en-villa-crespo--11526302) |

*Homog.: superficie homogeneizada, con sótano y entrepiso al 50%.*

**Referencias de la misma calle** (chicas, no entran en la grilla, sirven para controlar):

| Dirección | Sup. | Precio (USD) | USD/m² | Nota | Link |
|---|---|---|---|---|---|
| **Camargo al 500** (e/ Malabia y Scalabrini Ortiz) | 45 m², frente ~3 m | 135.000 | 3.000 | "PROPIEDAD NO DISPONIBLE" (¿vendido o retirado?) | [Brick 1025678](https://www.brick.com.ar/ficha/1025678) |
| Camargo 600 | 54 m² | 135.000 | 2.500 | 20 años | [Buscainmueble 16826327](https://www.buscainmueble.com/local-en-venta-en-villa-crespo--16826327) |
| Camargo e/ Gurruchaga y Acevedo | 89 m² | **no encontrado** (precio a consultar) | — | 50 años | [Argenprop 16352563](https://www.argenprop.com/local-en-venta-en-villa-crespo--16352563) |

**Descartados:** Corrientes 4900 de 915 m² a USD 495.000 (es lote o edificio, no local comparable); locales de galería de 26 m²; Corrientes 4200 (es Almagro, fuera del radio); Corrientes 5246 de 369 m² (el precio no aclara si es venta o alquiler); Gurruchaga 900 de 300 m² a USD 1.200.000 (no pude atar precio y ficha).

### Dispersión (precios publicados, sin ajustar; n = 12)

- Mínimo USD 1.399/m², máximo USD 5.556/m².
- **Mediana USD 3.045/m²**, media USD 2.999/m².
- Cuartiles: Q1 USD 2.422 y Q3 USD 3.263.
- Coeficiente de variación: **34%**. La dispersión es alta, como es habitual en locales.

Control externo: Properati informa un **precio medio de USD 3.000/m²** para locales en venta en Villa Crespo ([Properati](https://www.properati.com.ar/s/villa-crespo/local/venta)). Mudafy informa **USD 2.551/m²** para comercios en Villa Crespo, contra USD 2.200 en CABA, a noviembre de 2026 ([Mudafy VC](https://mudafy.com.ar/venta/comercios/caba-villa-crespo)). La muestra queda en línea con ambos.

### Ajustes al sujeto

**Supuestos del sujeto** (ver sección 5):
- Calle secundaria en zona comercial.
- 241 m² cubiertos.
- Edificio usado de más de 40 años, en estado regular a bueno.
- Mitad de cuadra, sin esquina.
- Frente estándar repartido en dos locales.

**Criterios de ajuste:**
- **Ubicación.** Avenida Corrientes: −20%. Núcleo outlet de Gurruchaga y Aguirre: −15%. Av. Córdoba: −10%. Rojas y Pringles: −5%. Darwin, zona Warnes, más débil para comercio: +5%. El descuento contra Corrientes se apoya en la renta: los alquileres sobre la avenida duplican a los de calles secundarias (sección 3).
- **Superficie.** El USD/m² cae con el tamaño: −2% a −4% para comparables de 176 a 211 m² (más chicos que el sujeto), −10% para el de 135 m², +3% a +8% para los de 290 a 378 m².
- **Estado.** A estrenar o hasta 2 años: −18% a −20%. Unos 5 años: −15%. 20 años: −7%. Usado de 60 años o sin dato: 0.
- **Otros.** Vidriera de 15 m (V6): −5%. Uso mixto taller y viviendas (V8): +5%.
- **Esquina:** ningún comparable es esquina a la vista, así que no ajusto.

| # | USD/m² publicado | Ubic. | Sup. | Estado | Otros | Factor | **USD/m² ajustado** |
|---|---|---|---|---|---|---|---|
| V1 | 3.250 | −15% | −3% | 0 | 0 | 0,82 | 2.665 |
| V2 | 2.016 (homog.) | −10% | −3% | 0 | 0 | 0,87 | 1.754 |
| V3 | 3.301 | −5% | −2% | −20% | 0 | 0,73 | 2.410 |
| V4 | 2.985 | −20% | −3% | −7% | 0 | 0,70 | 2.090 |
| V5 | 3.105 | −20% | −4% | 0 | 0 | 0,76 | 2.360 |
| V6 | 3.250 | −5% | −3% | −18% | −5% | 0,69 | 2.242 |
| V7 | 2.754 | 0 | −2% | 0 | 0 | 0,98 | 2.698 |
| V8 | 1.399 | +5% | +8% | 0 | +5% | 1,18 | 1.651 |
| V9 | 2.557 | −10% | −4% | −20% | 0 | 0,66 | 1.688 |
| V10 | 1.891 (homog.) | −20% | +3% | 0 | 0 | 0,83 | 1.570 |
| V11 | 3.926 | −15% | −10% | 0 | 0 | 0,75 | 2.944 |
| V12 | 5.556 | −15% | −6% | −15% | 0 | 0,64 | 3.556 *(outlier, excluido)* |

**Resultado ajustado, sin V12 (n = 11):**
- Q1 **USD 1.721/m²**, mediana **USD 2.243/m²**, Q3 **USD 2.538/m²**.
- El coeficiente de variación baja de 34% a ~21%.

Control con la misma calle: los locales chicos de Camargo (USD 2.500 a 3.000/m² para 45 a 54 m²), descontados un 25% a 30% por la diferencia de tamaño, dan USD 1.750 a 2.200/m². Queda dentro del rango ajustado.

### De valor de publicación a valor de cierre

- Mudafy informa que en CABA los comercios **cierran en mediana 8,4% por debajo del precio publicado** ([Mudafy CABA](https://mudafy.com.ar/venta/comercios/caba)).
- El Índice M² Real (UCEMA, RE/MAX y Reporte Inmobiliario) mide **−4,75%** para departamentos usados en septiembre de 2026 ([La Nación](https://www.lanacion.com.ar/propiedades/casas-y-departamentos/precio-publicado-vs-precio-de-cierre-cuanto-se-negocia-hoy-un-departamento-usado-en-caba-editada-nid25112026/)). Los locales negocian más que las viviendas.
- Villa Crespo tiene hoy **22,7% de locales vacíos**, segundo eje peor de 48 relevados por el IDECBA en el segundo cuatrimestre de 2026, contra 10,7% de promedio en CABA ([Pura Ciudad](https://www.puraciudad.com.ar/la-ocupacion-de-locales-comerciales-cayo-en-la-ciudad-y-alcanzo-su-nivel-mas-bajo-desde-2022/), [Facundo Polo](https://www.facundopolo.com/2026/11/cada-vez-mas-persianas-bajas-en-caba-los-barrios-donde-uno-de-cada-cuatro-locales-esta-vacio.html)). Además, varios comparables llevan meses o años publicados.

**Brecha aplicada: 10% en el valor base, 5% en el techo y 15% en el piso.**

**Valor por comparables (cierre):**

| | USD/m² publicado ajustado | Brecha | USD/m² cierre | × 241 m² |
|---|---|---|---|---|
| Piso | 1.721 (Q1) | 15% | 1.463 | **USD 352.000** |
| Base | 2.243 (mediana) | 10% | 2.018 | **USD 486.000** |
| Techo | 2.538 (Q3) | 5% | 2.411 | **USD 581.000** |

---

## 3. Comparables de ALQUILER (locales)

| # | Dirección | Sup. (m²) | Precio publicado | USD/mes (BNA $1.625) | USD/m²/mes | Datos | Link |
|---|---|---|---|---|---|---|---|
| A1 | Av. Corrientes 5700 | PB 200 + 1P 180 + 80 descubiertos | **USD 3.000** | 3.000 | 10,3 (homog. 290) / 15,0 (sólo PB) | A estrenar, apto todo rubro | [Argenprop 16549412](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--16549412) |
| A2 | Av. Corrientes 5700 | 201 cub. | **USD 2.500** | 2.500 | 12,4 | 20 años, 4 baños | [Argenprop 14943277](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--14943277) |
| A3 | Av. Corrientes 4700 | 190 | Renta en curso **USD 3.500** (el aviso de venta V5 la declara) | 3.500 | 18,4 | Contrato vigente según aviso | [Zonaprop *(listado)*](https://www.zonaprop.com.ar/locales-comerciales-villa-crespo-150-300-m2.html) |
| A4 | Malabia al 500 | 150 | $2.800.000 + $680.000 expensas | 1.723 | 11,5 (sin expensas) | Planta versátil | [Braica 3507101](https://www.braica.com.ar/p/3507101-Local-en-Alquiler-Venta-en-Villa-Crespo-Malabia-al-500) |
| A5 | Malabia 500, **1er piso** | 150 cub. / 159 tot. | $790.000 | 486 | 3,2 | Planta alta por escalera | [Argenprop 16295358](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--16295358) |
| A6 | Murillo 500 | 120 cub. | $1.100.000 con expensas incluidas | 677 | 5,6 | 6 años, 2 baños | [Argenprop 15535846](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--15535846) |
| A7 | **Camargo 700** (el texto dice 790) | 86 cub. | $800.000 + $68.000 expensas | 492 | 5,7 (sin expensas) | 40 años. Ajuste trimestral por IPCBA | [Argenprop 16494162](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--16494162) |
| A8 | **Camargo 500** (el texto dice 570) | 120 | $1.300.000 | 800 | 6,7 | Apto todo rubro, a 25 m de la zona comercial | [Argenprop *(listado)*](https://www.argenprop.com/locales/villa-crespo/dolares-hasta-800) |

**Referencias chicas en Camargo y Serrano:**
- 36,85 m² a USD 650 (17,6/m²): [Argenprop 16503599](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--16503599).
- 22 m² a USD 250 (11,4/m²): [Argenprop 16295550](https://www.argenprop.com/local-en-alquiler-en-villa-crespo--16295550).

**Dispersión (A1 a A8):** mínimo 3,2, **mediana 8,5**, media 9,2 y máximo 18,4 USD/m²/mes.

**Lectura:**
- Sobre **Av. Corrientes**, la renta va de 10 a 18 USD/m².
- En **calles secundarias, con locales de 86 a 150 m² en planta baja** (A6, A7, A8), va de **5,6 a 6,7 USD/m²** convertida al dólar de hoy.
- Ojo: esos tres avisos en pesos **no muestran fecha**. Por la numeración de Argenprop, que anclé en dos avisos cuya antigüedad informó el buscador, parecen de **2024**. Si fueran de entonces, al dólar de esa época equivalían a **9 a 10 USD/m²**. Es una inferencia, no un dato.

Controles de mercado:
- Properati informa **USD 15/m²/mes** como precio medio de locales en alquiler en Villa Crespo en mayo de 2026. Ese promedio incluye avenidas y locales chicos ([Properati alquiler](https://www.properati.com.ar/s/villa-crespo/local/alquiler)).
- Una nota sobre el relevamiento IDECBA da unos **$20.833/m²** (≈ USD 12,8) como precio pedido en Villa Crespo ([Facundo Polo](https://www.facundopolo.com/2026/11/cada-vez-mas-persianas-bajas-en-caba-los-barrios-donde-uno-de-cada-cuatro-locales-esta-vacio.html)).

**Renta de mercado estimada para el sujeto** (dos locales de unos 120 m² en una calle secundaria): **USD 9/m²/mes de base, con rango de 7 a 12.** Eso da USD 2.170/mes, o **USD 26.000/año** brutos.

### Tasa de capitalización

Rentabilidades implícitas en avisos de venta con renta:
- V5, Corrientes 4700: 3.500 × 12 / 590.000 = **7,1%**.
- Gurruchaga al 900 "con renta U$S 7.000" a USD 980.000: ≈ **8,6%**. No pude atar con certeza ese precio a esa superficie ([Zonaprop 57355575](https://www.zonaprop.com.ar/propiedades/clasificado/vecllcin-gurruchaga-al-900-villa-crespo-zona-outlet-local-57355575.html)).
- Scalabrini Ortiz 300, de 300 m², a USD 850.000 con renta de ~USD 6.000: ≈ **8,5%** ([Argenprop *(listado)*](https://www.argenprop.com/locales/venta/villa-crespo)).

Promedio de oferta para locales en CABA: **9,54% bruto** según Inmocheck, citado en prensa ([iProfesional](https://www.iprofesional.com/realestate/466659-donde-invertir-en-propiedades-para-alquilar-y-ganar-hasta-927-anual), [La Nación](https://www.lanacion.com.ar/propiedades/inversiones/rentabilidad-de-alquileres-en-caba-cuales-son-los-barrios-que-mas-pagan-nid24052026/); verificar la atribución exacta en la nota). Llevadas a precio de cierre, esas rentabilidades suben 0,5 a 1 punto.

**Tasa aplicada: 8% de base, con rango de 7% a 9,5%.**

| | Renta USD/m²/mes | Renta anual | Tasa | **Valor por renta** |
|---|---|---|---|---|
| Piso | 7 | 20.244 | 9,5% | **USD 213.000** |
| Base | 9 | 26.028 | 8,0% | **USD 325.000** |
| Techo | 12 | 34.704 | 7,0% | **USD 496.000** |

### Comparación de los dos métodos

En la base, el valor por renta (USD 325.000) queda **un 33% por debajo** del valor por comparables (USD 486.000). Es una brecha conocida en el mercado porteño de locales: los precios de venta en dólares descuentan rentas por debajo de la expectativa del vendedor y en parte funcionan como reserva de valor. Además, la vacancia del 22,7% del barrio presiona las rentas antes que los precios pedidos.

El método de comparables es más directo para una venta libre de ocupantes. El de renta es el más adecuado si hay inquilino. Pondero **60% comparables y 40% renta.**

---

## 4. VALOR ESTIMADO HOY (noviembre de 2026), versión 2

### Superficie que se valúa

Según el catastro (sección 1-bis), los 241 m² se reparten así:

| Componente | m² | Ponderación | m² homogeneizados | Supuesto |
|---|---|---|---|---|
| **Planta baja comercial** (dos locales de ~50 m² cada uno, frente total 9,91 m) | 100 | 1,00 | 100 | Ocupa todo el lote |
| **Planta alta** (vivienda u oficina, acceso propio) | 100 | 1,00 sobre valor residencial | 100 | Como muestran las fotos |
| **Superficie extra** (entrepiso, construcción en azotea o diferencia de cómputo) | 41 | 0,50 sobre valor residencial | 20,5 | Sin dato |

### Método 1: comparables por componente

**Planta baja (locales chicos en calle secundaria).** Las referencias más directas son los locales chicos de la misma calle y de calles secundarias del barrio:

| Referencia | Sup. | USD | USD/m² | Link |
|---|---|---|---|---|
| Camargo al 500 (misma cuadra) | 45 m² | 135.000 | 3.000 | [Brick 1025678](https://www.brick.com.ar/ficha/1025678) |
| Camargo 600 | 54 m² | 135.000 | 2.500 | [Buscainmueble 16826327](https://www.buscainmueble.com/local-en-venta-en-villa-crespo--16826327) |
| Gurruchaga 400 | 74 m² cub. | 130.000 | 1.757 | [Argenprop 16062485](https://www.argenprop.com/local-en-venta-en-villa-crespo--16062485) |
| Vera 600 (a estrenar) | 74 m² cub. | 139.900 | 1.890 | [Argenprop 17466906](https://www.argenprop.com/local-en-venta-en-villa-crespo--17466906) |

A esto se suma la mediana ajustada de los locales de 150 a 350 m² de la sección 2 (USD 2.243/m²), que para unidades de ~50 m² sube alrededor de un 15%.

| | USD/m² publicado | Brecha | USD/m² cierre | × 100 m² |
|---|---|---|---|---|
| Piso | 2.000 | 15% | 1.700 | 170.000 |
| Base | 2.400 | 10% | 2.160 | 216.000 |
| Techo | 2.800 | 5% | 2.660 | 266.000 |

**Planta alta (vivienda antigua sobre locales).** Referencias de PH antiguos de ~100 m² en Villa Crespo:
- Castillo 1500: 102 m², 60 años, USD 158.000 → **USD 1.549/m²** ([Argenprop, listado](https://www.argenprop.com/ph/venta/villa-crespo/dolares-hasta-200000)).
- Aráoz 500: 96 m², 5 ambientes, USD 156.000 → **USD 1.625/m²** ([Zonaprop 59308179](https://www.zonaprop.com.ar/propiedades/clasificado/veclphin-ph-en-villa-crespo-59308179.html)).
- Paysandú 2100: 30 años, **USD 2.000/m²** ([Mudafy 923063](https://mudafy.com.ar/ph/paysandu-2100-departamento-en-venta-923063)).

Para viviendas la brecha de negociación es de ~5% (Índice M² Real).

| | USD/m² cierre | × 120,5 m² homog. | Criterio |
|---|---|---|---|
| Piso | 1.000 | 120.500 | Si la planta alta es sólo **depósito u oficina accesoria** de los locales, o está en mal estado |
| Base | 1.568 | 189.000 | Vivienda antigua habitable (USD 1.650 publicados − 5%) |
| Techo | 1.900 | 229.000 | Vivienda en buen estado |

**Total por comparables:** piso **USD 290.500**, base **USD 405.000**, techo **USD 495.000**.

### Método 2: capitalización de renta por componente

**Locales en planta baja (~100 m²).** En Camargo, los locales chicos se alquilan a USD 11 a 18/m² (Camargo y Serrano: 22 a 37 m²) y los de ~86 m² a USD 6 a 9/m² (Camargo 700); ver sección 3.

| | USD/m²/mes | Renta anual | Tasa | Valor |
|---|---|---|---|---|
| Piso | 9 | 10.800 | 9,5% | 113.700 |
| Base | 12 | 14.400 | 8,0% | 180.000 |
| Techo | 15 | 18.000 | 7,0% | 257.100 |

**Planta alta (vivienda de ~100 a 120 m²).** El alquiler promedio en Villa Crespo es de unos $970.000/mes, según [Roomix, oct-2026](https://roomix.ai/roomix-index/villa-crespo). La renta bruta de viviendas en CABA va de 4,5% a 6% ([Zonaprop](https://www.zonaprop.com.ar/blog/wp-content/uploads/2026/11/INDEX_CABA_REPORTE_2026-10.pdf), [La Nación](https://www.lanacion.com.ar/propiedades/inversiones/rentabilidad-de-alquileres-en-caba-cuales-son-los-barrios-que-mas-pagan-nid24052026/)).

| | USD/mes | Renta anual | Tasa | Valor |
|---|---|---|---|---|
| Piso | 500 | 6.000 | 6,0% | 100.000 |
| Base | 650 | 7.800 | 5,0% | 156.000 |
| Techo | 800 | 9.600 | 4,5% | 213.300 |

**Total por renta:** piso **USD 213.700**, base **USD 336.000**, techo **USD 470.500**. Con la composición real, los dos métodos se acercan: la diferencia en la base baja de 33% a 17%.

### Valor conciliado (60% comparables y 40% renta)

| | Comparables | Renta | **Valor conciliado** | USD/m² (sobre 241) | Equivalente en ARS (BNA $1.625, 27/11/2026) |
|---|---|---|---|---|---|
| **Piso** | 290.500 | 213.700 | **USD 260.000** | 1.079 | ≈ $422 millones |
| **Base** | 405.000 | 336.000 | **USD 375.000** | 1.556 | ≈ $609 millones |
| **Techo** | 495.000 | 470.500 | **USD 485.000** | 2.012 | ≈ $788 millones |

**Cómo se llega a cada número:**
- **Piso:** locales al cuartil bajo con brecha del 15%, planta alta tratada como accesoria, y rentas bajas a tasas exigentes.
- **Base:** locales chicos de calle secundaria a USD 2.160/m² de cierre, planta alta como vivienda antigua habitable, y rentas medias.
- **Techo:** locales a USD 2.660/m² de cierre, vivienda en buen estado, y rentas altas.

Las tres cifras son valores de **cierre**. El precio de publicación razonable hoy rondaría **USD 410.000 a 420.000**.

**Control:** el valor como terreno para demoler y construir (USD 130.000 a 155.000) queda muy por debajo del piso, así que no lo condiciona.

**Cambio respecto de la versión 1:** la base baja de USD 420.000 a **USD 375.000** (−11%). La causa es que sólo ~100 m² son locales a la calle; el resto es planta alta, que vale menos por m².

---

## 5. VALOR ESTIMADO A JULIO DE 2024

**No encontré un índice público de precios de venta de locales comerciales en CABA** (busqué Reporte Inmobiliario, colegios de corredores, Zonaprop, Properati, Mudafy y CBRE). Por eso uso dos índices residenciales como aproximación y los corrijo con indicadores propios del segmento comercial.

| Índice | Julio 2024 | Último dato | Relación jul-24 / hoy |
|---|---|---|---|
| **Index Zonaprop**, precio **publicado** de deptos en CABA (USD/m²) | 2.286 ([Forbes, 31-jul-2024](https://www.forbesargentina.com/negocios/cuanto-aumento-valor-metro-cuadrado-ciudad-lo-va-2024-n56898)) | 2.493 en oct-2026 ([Index oct-2026](https://www.zonaprop.com.ar/blog/wp-content/uploads/2026/11/INDEX_CABA_REPORTE_2026-10.pdf)) | **0,917** |
| **Índice M² Real** (UCEMA, RE/MAX y Reporte Inmobiliario), precio de **cierre** de deptos usados | 2.008 a 2.131 (la serie se revisó entre informes: [jul-2026](https://ucema.edu.ar/sites/default/files/2026-08/Informe_M2_Real_Julio_2026.pdf), [ago-2026](https://ucema.edu.ar/sites/default/files/2026-09/Informe_M2_Real_Agosto_2026.pdf)) | 2.097 en sep-2026 ([informe sep-2026](https://ucema.edu.ar/sites/default/files/2026-10/Informe_M2_Real_Septiembre_2026.pdf)) | **0,96 a 1,02** |

Corrección por el segmento comercial:
- En agosto de 2024 la ocupación de locales en los principales ejes de CABA **superaba el 95%** ([Infobae, 31-ago-2024](https://www.infobae.com/economia/2024/08/31/aunque-la-economia-se-recupera-lentamente-la-ocupacion-de-locales-en-los-principales-focos-comerciales-de-caba-supera-el-95/)).
- En 2026 la ocupación cayó a 89,3%, la más baja desde 2022, y **Villa Crespo llegó a 20% a 22,7% de locales vacíos** (IDECBA, fuentes citadas arriba).
- O sea, el mercado comercial del barrio **se debilitó** entre 2024 y 2026, mientras el residencial subía poco. Los locales probablemente rindieron igual o peor que las viviendas.

**Factor aplicado (valor jul-24 / valor hoy):**
- Base **0,98**: promedio de los dos índices (0,95) más 3 puntos por la mejor situación comercial de 2024.
- Piso: **0,92** (sólo Index Zonaprop).
- Techo: **1,05** (cierre plano más el deterioro comercial).

Control por renta: los alquileres de locales en calles secundarias valían en 2024 unos USD 9 a 10/m² al dólar de entonces (sección 3), algo por encima de su equivalente en dólares de hoy. Eso apoya un factor igual o levemente mayor que 1 para la parte comercial.

| | Hoy (v2) | Factor | **Julio 2024** | USD/m² | Equivalente en ARS (BNA $951,50, 31/07/2024) |
|---|---|---|---|---|---|
| **Piso** | 260.000 | 0,92 | **USD 240.000** | 996 | ≈ $228 millones |
| **Base** | 377.000 | 0,98 | **USD 370.000** | 1.535 | ≈ $352 millones |
| **Techo** | 485.000 | 1,05 | **USD 510.000** | 2.116 | ≈ $485 millones |

*(En la versión 1 la tabla era USD 275.000 / 415.000 / 575.000. Queda superada por el dato catastral.)*

**Conclusión:** en dólares, el valor de julio de 2024 es **prácticamente el mismo que hoy**. La diferencia está dentro del margen de error. Lo que sí cambió mucho es el equivalente en pesos: si el reclamo se expresa en pesos, la fecha de conversión importa mucho más que la fecha de tasación.

---

## 6. Supuestos asumidos por falta de datos y su impacto (versión 2)

Todos los impactos se miden sobre la **base de hoy, USD 375.000**. Los datos que **ya se verificaron** con el GCBA están marcados.

| # | Supuesto adoptado | Alternativa | Impacto en la base |
|---|---|---|---|
| ✔ | ~~Esquina~~ **Verificado: no es esquina** (33 m a Scalabrini Ortiz) | — | — |
| ✔ | ~~Frente~~ **Verificado: 9,91 m, con dos vidrieras y una puerta de acceso a la planta alta** (fotos 1997 y 2007) | Que hoy un local haya perdido su vidriera | −5% a −10% |
| 1 | **Estado regular**, como se veía en 2007; habitable y operable sin obra mayor | **Estado malo**: reciclaje integral de un edificio de principios del siglo XX, a USD 400–600/m² × 241 m² = USD 96.000 a 145.000, más riesgo de obra | **−25% a −35%**, unos **USD 245.000 a 280.000** |
| | | Fachada y locales reciclados | +8% a +12% |
| 2 | **Libre de ocupantes** | Locales alquilados a renta de mercado | Converge al método de renta: unos **USD 335.000 a 360.000** (−5% a −10%) |
| | | Locales a renta baja con contrato largo | −10% a −15% |
| | **Street View de oct-2025: los dos locales funcionan y la planta alta está habitada** → el escenario con inquilino es el más probable | | |
| | | Planta alta ocupada por un inquilino de vivienda (ley de alquileres) | −5% a −10% adicional |
| | | Ocupante sin título o en litigio | −25% a −40% |
| 3 | **Composición de los 241 m²:** 100 m² de locales en PB, 100 m² de planta alta como vivienda, 41 m² extra al 50% | **Planta alta sólo accesoria** (depósito u oficina de los locales, sin uso independiente) | −15% a −20%, unos USD 300.000 a 320.000 |
| | | Los 41 m² extra son **entrepiso útil de los locales** (ponderado al 0,6 del valor comercial) | +3% a +5% |
| | | Los 41 m² no existen físicamente (cómputo AGIP) | −4% |
| 4 | **Cómo se reparten las 2 UF:** se valúa el edificio completo (las dos UF) | Si el reclamo es sobre **una sola UF** (por ejemplo, los dos locales sin la planta alta, o al revés) | Hay que valuar esa UF sola: **locales en PB solamente ≈ USD 200.000 a 235.000**; **planta alta sola ≈ USD 160.000 a 190.000** |
| 5 | **Venta en bloque** | Venta separada de cada UF | +5% a +10% bruto, con más tiempo de venta |
| 6 | **Brecha de negociación** del 10% en locales y 5% en vivienda | ±5 puntos | ±4% |
| 7 | **Tasas de capitalización** de 8% (locales) y 5% (vivienda) | ±1 punto | ±5% sobre el valor conciliado |
| 8 | Uso comercial permitido sin restricciones | Restricciones de rubro o de habilitación | No cuantificable |

**Combinación desfavorable realista** (mal estado, planta alta sólo accesoria y locales alquilados a renta baja): **USD 200.000 a 240.000**. Queda cerca del valor del lote para demoler y reconstruir (USD 130.000 a 155.000).
**Combinación favorable** (buen estado, libre, planta alta como vivienda independiente y entrepisos útiles): **USD 440.000 a 490.000**.

---

## 7. Nivel de confianza y qué dato la mejoraría más

**Confianza: media** (en la versión 1 era baja a media). El rango razonable queda en **±20% a 25% alrededor de la base**.

Mejoró porque **el catastro oficial resolvió frente, fondo, terreno, cantidad de plantas, esquina, régimen de PH y normativa**, y las fotos oficiales muestran la tipología del edificio.

Sigue sin resolverse:
- El **estado actual**: las fotos oficiales son de 1997 y 2007.
- **Cómo se reparten las dos UF** y qué son los 41 m² extra.
- La **ocupación** actual.
- Los comparables siguen siendo valores de oferta.

**El dato que más mejoraría la estimación es el reglamento de copropiedad o el plano de PH (o los informes de dominio de las 2 UF).** Dice qué superficie y qué porcentaje tiene cada unidad, y si la planta alta es una vivienda independiente o parte de los locales. Mueve el valor entre −20% y +5% y, sobre todo, define **qué se está reclamando**, si es una UF o las dos.

**El segundo dato en importancia son las capturas de Street View con fecha** (instrucciones en la sección 1-bis). Actualizan el estado y la ocupación de la fachada a 2024–2026 sin necesidad de entrar.

**Otras consultas útiles:**
- El croquis oficial de parcela (link en la sección 1-bis).
- Un informe de deuda de ABL con la partida 225810.
- El contrato de alquiler, si existe.

---

### Valores de la versión 1 (superados, sólo como referencia)

La versión 1 valuaba los 241 m² completos como superficie de local, antes de conocer el dato catastral:
- **Hoy:** USD 300.000 / 420.000 / 545.000.
- **Julio 2024:** USD 275.000 / 415.000 / 575.000.

Los comparables y la grilla de ajustes de las secciones 2 y 3 siguen siendo válidos como datos de mercado.

---

---

## Valor de referencia de los locales (resumen)

> ### **USD 100.000 por local · USD 200.000 los dos locales de planta baja (~100 m²)**
> Rango: USD 150.000 a 260.000 los dos (USD 75.000 a 130.000 por local). Inmueble completo, con planta alta: **USD 375.000** (rango USD 260.000 a 485.000).
>
> <sub>Valor del m² de local en planta baja: **USD 2.000/m²** de cierre por método mixto (60% comparables a USD 2.160/m² y 40% renta a USD 1.800/m²); publicado: USD 2.400/m². Inmueble completo: USD 1.556/m² sobre 241 m². Julio 2024: ≈ USD 1.960/m² de local.</sub>

---

## Anexo: cálculo reproducible

El script `investigacion/evidencia/camargo-514-522_calculo.py` reproduce la grilla de ajustes y los cálculos de la versión 1 y de la versión 2 (por componente). Para correrlo: `python3 investigacion/evidencia/camargo-514-522_calculo.py`.

Evidencia de la verificación oficial: `investigacion/evidencia/camargo-514-522/`, con fotos de fachada, la captura del Mapa Interactivo, el croquis (PNG y SVG) y las respuestas JSON de las APIs del GCBA en `gcba-api/`.
