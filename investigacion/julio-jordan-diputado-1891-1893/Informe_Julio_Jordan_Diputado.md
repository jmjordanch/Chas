# Julio Jordán, diputado provincial (1891-1893): informe OSINT

**Proyecto:** *Dinastía Jordán — la historia en la sangre*, Capítulo IV (Julio Jordán)
**Investigador:** Cacho
**Para:** Dr. Juan Manuel Jordán Chelini
**Fecha de la corrida:** 19/12/2026
**Carpeta:** `investigacion/julio-jordan-diputado-1891-1893/`. Equivale a `D:\Dinastía JORDAN\Libro\Julio Jordan - Diputado 1891-1893\`.

Estatus usados: **PROBADO / HIPÓTESIS FUERTE / HIPÓTESIS / PENDIENTE**.

---

## 0. Advertencias de método (leer antes que nada)

### Dónde corrió esta pasada
- Corrió en un contenedor en la nube, no en la PC del proyecto. No tuve acceso a `D:\`, a los ledgers ni a los borradores del Capítulo IV; tampoco los modifiqué.
- La carpeta de entregables está en el repositorio. Para pasarla a la ruta de Windows hay que copiarla.

### Accesos bloqueados por la red de la sesión
- Bloqueados: el servidor `intranet.hcdiputados-ba.gov.ar`, `koha.senado-ba.gov.ar`, SEDICI, `cdsa.aacademica.org`, Ibero-Amerikanisches Institut, Trapalanda, Biblioteca del Congreso y Wikisource.
- Respondieron 403: HathiTrust, FamilySearch y Hemeroteca Digital de la BNE.
- La API de Google Books respondió 429.
- En Internet Archive las **imágenes de página** están bloqueadas (servidores `ia8xxxx.us.archive.org`). Sí se lee el texto OCR.
- La lista completa está en el Anexo A.2. Ningún bloqueo se registra como resultado negativo.

### La fuente principal es OCR malo
El hallazgo grande de la corrida es que *La Prensa* de Buenos Aires 1891-1893 está digitalizada en Internet Archive, colección `la-prensa`.
- Se descargó el texto OCR de los **564 números** disponibles entre el 1/4/1891 y el 31/12/1893 y se los barrió completos.
- Ese OCR mezcla columnas y deforma letras. Toda cita de *La Prensa* en este informe es **lectura de OCR normalizada**: entre corchetes va lo reconstruido o ilegible.
- Por la regla 8, **ninguna cita de prensa debe ir al libro sin cotejarla con la imagen** (Internet Archive desde otra red, microfilm de la BNMM o colección del diario).
- Los extractos en bruto están en `fuentes/la-prensa_ocr/`.
- Cobertura: faltan muchos números. Marzo de 1893 no está, de junio de 1892 hay solo 3 números y de 1891-1892 hay entre 7 y 19 números por mes. Un cero en *La Prensa* vale solo para los números que existen.

### Leyes provinciales
- Las leyes 2380 a 2518 se tomaron de normas.gba.gob.ar.
- El «texto original» de cada ley es el escaneo de *Leyes del Estado y Provincia de Buenos Aires*: páginas con la fórmula de sanción y las firmas de los presidentes de cada Cámara.
- Se pasaron por OCR la primera y las dos últimas páginas de cada ley. La ley 2444 se pasó completa.
- Escaneos y OCR de las leyes clave en `fuentes/leyes_pba/`; tabla completa en `fuentes/tabla_leyes_PBA_2403-2495.csv`.

---

## 1. Resumen de una página

> **Actualización del barrido final.** Los **Diarios de Sesiones de la Cámara de Diputados de la Provincia de 1891, 1892 y 1893 están digitalizados con vista completa en Google Books.** Esto contradice lo que informó la DIL el 18/12/2026. Los tomos son:
> - 1891: [`C1E7AQAAMAAJ`](https://books.google.com/books?id=C1E7AQAAMAAJ)
> - 1892: [`2lA7AQAAMAAJ`](https://books.google.com/books?id=2lA7AQAAMAAJ) y [`2oQ_AQAAMAAJ`](https://books.google.com/books?id=2oQ_AQAAMAAJ)
> - 1893: [`51E7AQAAMAAJ`](https://books.google.com/books?id=51E7AQAAMAAJ)
>
> Desde aquí solo pude leer los fragmentos de texto que devuelve el buscador de Google Books: la página y el PDF piden un captcha de Google, bloqueado en esta red. Con esos fragmentos se probaron:
> - el **diploma**;
> - su **comisión de 1893**;
> - **tres proyectos de su autoría**;
> - **dos licencias**.
>
> El detalle está en la sección 7. Lo que sigue integra esos datos.

> **Actualización (tercera pasada, 19/12/2026, noche): tomos de 1891 y 1892 leídos completos.** Usted bajó los PDF de Google Books a Drive («Diputados PBA»). Les extraje la capa de texto e indexé todas las apariciones de «Jordan»: 120 en el tomo de 1891 (1.029 pp.) y 69 en el de 1892 (599 pp.). La mayoría son listas de asistencia. Lo sustantivo está en la sección 9; extractos por página en `fuentes/ds_diputados/`. Lo nuevo y PROBADO es esto:
> - **Comisiones:** **Reglamento** en 1891 (22/5/1891) y **Segunda de Legislación** en 1892 (10/5/1892). Con la Primera de Hacienda de 1893, quedan las tres.
> - **Proyecto Collado–Jordán:** texto completo, presentado el 2/6/1891.
> - **Discurso de estreno:** 25/8/1891, en defensa de los arts. 6 y 7 de su proyecto.
> - **Episodio de Luján (4/8/1891):** el DS transcribe la exposición del presidente del Concejo, **Jacinto Sein**, con la nómina de quienes acompañaron a Jordan. La moción Niño fue rechazada.
> - **Votación nominal de la Asamblea Legislativa (23/3/1892):** Jordan votó por **Roque** Sáenz Peña para senador nacional.
> - **1892:** fundó un proyecto para cobrar sin multa la Contribución Directa y Patentes (3/5); habló por la Justicia de Paz rentada (5/8) y pidió votación nominal (9/9).
> - **Licencia de diciembre de 1892:** «durante un mes», por tener que ausentarse de la capital.
>
> Los dos archivos de 1892 son el mismo tomo escaneado dos veces.

> **Actualización (cuarta pasada, 19/12/2026, noche): tomo de 1893 leído completo.**
> - El PDF tiene 1.663 páginas, con las sesiones del 25/4 al 25/7/1893 y las de la Legislatura de 1894.
> - **Jordan está entre los presentes de la última sesión, el 25/7/1893** (52 diputados al abrir). La declaración contra el decreto nacional que intervenía el **Banco de la Provincia** se aprobó «por 32 votos», sin votación nominal: su voto individual no consta.
> - **La «licencia» de junio de 1893 no fue una licencia larga.** El 23/6/1893 pidió permiso para retirarse de esa sesión: «tengo necesidad de retirarme». Según Villamayor, eran «motivos privados, poderosos, que requieren su inmediata presencia en su casa».
> - **Proyectos de 1893:** Hermanas de los Pobres de Luján (19/5/1893), que pasó a la Primera de Hacienda, su propia comisión, sin despacho antes del cierre; y contadores públicos (14/7/1893).
> - **Votación nominal del 28/4/1893:** en el desempate por la presidencia provisoria votó por **Carbonell**, que perdió 20 a 10 con Villamayor.
> - **1894:** no integra la Cámara elegida bajo la intervención. Los 13 electos de la 1.ª sección son otros.
> - El detalle está en la sección 10.

### Qué quedó PROBADO

0. **Diploma.** El decreto aprobatorio de la elección del 29/3/1891 (Registro Oficial de la Provincia de 1891) nombra electos por la 1.ª sección a «…José V. Martinez, Luis Lacasa, **Julio Jordan** y Narciso Agüero». El mismo texto está en el Diario de Sesiones de 1891.
1. **Candidatura.** Un «Julio Jordan» fue candidato a diputado por la **1.ª sección electoral** el 29/3/1891.
   - Iba en la **cuota del partido situacionista** (el del gobernador Julio A. Costa, también llamado Partido Provincial).
   - Esa cuota estaba dentro de la **lista mixta** pactada con la Unión Cívica.
   - Fuentes: *La Prensa*, 25/3/1891 y 29/3/1891.
2. **Convocatoria y mandato.**
   - La elección la convocó el decreto del 27/2/1891, bajo la **Ley 2399** (sancionada el 25/2/1891).
   - La 1.ª sección elegía **13 diputados por tres años**.
   - Esa sección incluía **Luján, Morón y Mercedes**, pero **no Pilar**, que estaba en la 2.ª.
   - Constitución de 1889, art. 65: el cargo de diputado dura tres años y la Cámara se renueva por tercios.
3. **Moción Niño (4/8/1891).** En la sesión de Diputados del 4/8/1891 el diputado Niño propuso que la Cámara pidiera explicaciones al **«diputado Jordan»**.
   - La base era una exposición del **presidente de la municipalidad de Luján**: Jordan, con otras personas, habría intentado «obligar á los concejales á aprobar la eleccion municipal».
   - Jordan contestó en el recinto y **la moción fue rechazada**.
   - El episodio **ata la banca a Luján** y empuja la identidad con el escribano.
4. **Ley de escribanos (25/8/1891).** En la sesión de Diputados del 25/8/1891, sobre el proyecto de escribanos, «el Sr. Jordan pronunció un extenso discurso» defendiendo artículos del proyecto originario que la comisión había suprimido.
   - El proyecto se sancionó el **30/10/1891** como **Ley 2444**, sobre el título de escribano público.
   - Que sea el mismo proyecto es HIPÓTESIS FUERTE.
5. **Banco Hipotecario (septiembre de 1891).** El PE concedió **«al escribano don Julio Jordan»** la escribanía que regenteaba en el **Banco Hipotecario** Pedro Nolasco Blanco (*La Prensa*, 17/9/1891). Es un cargo paralelo a la banca.
   - En noviembre de 1893 un «escribano Julio Jordan» sigue actuando en operaciones del Banco Hipotecario (*La Prensa*, 25/11/1893).
6. **Bloque político.** Julio Jordan firma con la mayoría del **Partido Provincial** de la Cámara:
   - el ultimátum al diputado Tomás M. Márquez para que renuncie a la banca (La Plata, 30/1/1892);
   - las felicitaciones a **Roque Sáenz Peña** por su elección de senador nacional, contestadas por él (24/3/1892).
7. **Las firmas de las leyes corrigen a Wikipedia.** Por Diputados firmaron:
   - **Eduardo Sáenz**: mayo de 1891 a febrero de 1892, y otra vez en mayo de 1893;
   - **Casimiro Villamayor (h.)**: junio de 1892 a enero de 1893;
   - **Julio Llanos**: julio de 1892 y diciembre de 1892 a febrero de 1893;
   - **Benjamín C. González** y **Nicasio V. Carbonell**: ocasionalmente.

   En **1893 se sancionó una sola ley antes de la caída**: la 2495, sancionada el 29/5/1893. Después, ninguna hasta la 2496, promulgada el 2/6/1894.
8. **La tensión del 25 de julio de 1893 queda resuelta.**
   - Ese día **no hubo ningún acto de intervención**. El decreto nacional de desarme de Buenos Aires es del 8/7/1893.
   - El **25/7/1893 la Cámara de Diputados sesionó** por última vez en forma regular: debate político y «minuta de declaracion sancionada» contra los decretos del PE Nacional (*La Prensa*, 26/7/1893).
   - La **Ley nacional 2947** de intervención se sancionó el 10/8/1893 y se promulgó el 14/8/1893.
   - El interventor Olivera, por decretos del 28/8/1893, declaró «tácitamente la caducidad de los poderes legislativo, ejecutivo y judicial».
   - La fecha del Senado es, por tanto, la de la **última sesión**, y «por intervención» indica la **causa jurídica**. Es HIPÓTESIS FUERTE.
9. **El 16/8/1893 la Cámara fue impedida de sesionar.** Por orden del interventor, transmitida por el general Bosch, se prohibió a la Cámara reunirse.
   - Los diputados se juntaron igual en el recinto.
   - Aprobaron que constara en acta que lo abandonaban «cediendo á la intimacion del ejército de línea de la nacion».
   - Entre los presentes figura **«J[uli]o Jordan»** (*La Prensa*, 17/8/1893; OCR «Julia Jordan»).
10. **Unión Provincial del Pilar (10/12/1893).** En casa de **Juan R. Jordan** se instaló el comité local de la **Unión Provincial**.
    - Fueron delegados ante el comité central **«Julio Jordan y Vicente A. Merlo»**; Merlo era secretario del Senado provincial.
    - Fuente: *La Prensa*, 11/12/1893. Confirma el dato del proyecto, ahora con fuente exacta.

11. **Actuación documentada en el Diario de Sesiones** (fragmentos de Google Books):
    - proyecto **Collado–Jordán** sobre requisitos para el título de escribano (1891);
    - **vocal de la comisión Primera de Hacienda** (1893);
    - proyecto de subsidio de 10.000 pesos a las **«Hermanas de los Pobres» de Luján** para un hospital (1893);
    - proyecto sobre **contadores públicos** (1893);
    - licencias en 1892 (seis sesiones) y en junio de 1893;
    - presente en la Asamblea del 1/5/1893.
    - **Tomo de 1893 completo** (sección 10): presente el 25/7/1893; la licencia de junio fue para retirarse de la sesión del 23/6; Hermanas de los Pobres (19/5) y contadores (14/7) sin sanción; voto por Carbonell el 28/4/1893; no integra la Cámara de 1894.
    - **Ampliado con los tomos completos de 1891 y 1892** (sección 9): comisiones de Reglamento (1891) y Segunda de Legislación (1892), texto del proyecto Collado–Jordán, discurso de estreno del 25/8/1891, voto por Roque Sáenz Peña en la Asamblea del 23/3/1892, proyecto de impuestos sin multa (3/5/1892), debate de Justicia de Paz (5/8/1892) y licencia de diciembre de 1892.
12. **Identidad con el escribano de Luján: PROBADO por convergencia** (ver Bloque A).
    - El Diario de Sesiones de 1891 transcribe la exposición del Concejo de Luján («Lujan, Julio 29 de 1891»): «se presentó á la casa municipal el Diputado Provincial señor Julio Jordan».
    - El escribano Julio Jordan tenía escribanía en Luján (1888-1889).
    - En 1928, *Fray Mocho* llama al escribano de Quemú-Quemú «ex-diputado provincial y decano de los escribanos públicos del Territorio».

### Qué NO quedó probado
- **El voto de cada ley.** Las votaciones fueron casi siempre por signos, «se vota y resulta afirmativa», sin nombres, así que el voto individual en general no consta. Esto incluye la declaración del 25/7/1893.
- **El 16/8/1893 no está en el Diario de Sesiones.** El tomo salta del 25/7/1893 al 20/4/1894. Para esa reunión la única fuente sigue siendo *La Prensa*.
- **Frente delicado: la condena de 1894.**
  - *La Prensa* del 14/8/1894 trae un «fallo condenando á Julio Jordan á la pena de un año de [ilegible]…», en la causa por la perforación de cédulas del Banco Hipotecario. La sentencia la dictó el juez del crimen Alcorta.
  - El condenado es «el escribano del Banco Hipotecario Sr. Julio Jordan», el mismo cargo que el PE había concedido al escribano Julio Jordan en septiembre de 1891.
  - Identidad con el diputado: **HIPÓTESIS FUERTE**. Alcance y firmeza de la condena: **PENDIENTE** (expediente).
- **Qué hizo durante la revolución (29/7 a 25/8/1893)**: sin datos.
- **Dónde se imprimía *La Verdad* en 1891-1893, quién atendió el Registro N.º 1 de Luján, domicilio en La Plata y bautismos de hijos**: sin datos web.

---

## 2. Bloques A a F, pregunta por pregunta

### Bloque A — Identidad

**A1. ¿El diputado es el escribano de Luján?**

**Estatus: PROBADO por convergencia.** Corrige la versión anterior de este mismo informe, que lo daba como HIPÓTESIS FUERTE. Ningún documento de 1891-1893 dice a la vez «diputado» y «escribano», pero:
- el diputado es «el Diputado Provincial señor Julio Jordan» que actúa en la municipalidad de Luján (DS 1891, exposición del 29/7/1891);
- el escribano Julio Jordan tiene escribanía en Luján (*La Nación*, agosto de 1888) y figura por Luján en la lista de escribanos del Registro Oficial de 1889;
- el diputado es coautor del proyecto de título de escribano y en el debate habla como del oficio: «El escribano está obligado á conocer los testigos» (DS 1891);
- *Fray Mocho* n.º 832 (1928) une «ex-diputado provincial» y escribano.

Lo que quedaría para blindarlo es un documento con diputado + escribano + Luján juntos, por ejemplo la nómina de la Cámara con profesión y domicilio.

Elementos independientes que concurren:

| # | Elemento | Fuente | Estatus del elemento |
|---|---|---|---|
| 0 | Decreto aprobatorio: «…Luis Lacasa, Julio Jordan y Narciso Agüero» electos por la 1.ª sección. *La Prensa* del 28/4/1891 trae el mismo dictamen («Julodordas» en su OCR). | Registro Oficial PBA 1891 ([xk0oAQAAMAAJ](https://books.google.com/books?id=xk0oAQAAMAAJ), [hIpctKNqMacC](https://books.google.com/books?id=hIpctKNqMacC)); DS 1891 ([C1E7AQAAMAAJ](https://books.google.com/books?id=C1E7AQAAMAAJ)) | PROBADO (cargo + fecha + sección) |
| 0b | «se presentó á la casa municipal el Diputado Provincial señor Julio Jordan» (exposición del Concejo de Luján, 29/7/1891, leída en la sesión del 4/8/1891) | DS 1891, pp. 388-396 impresas (PDF pp. 395-403); firmada por Jacinto Sein, presidente del Concejo Deliberante | PROBADO (cargo + lugar), verificado en el tomo completo |
| 0c | «Escribania del Sr. Julio Jordan» en Luján (avisos de remate) y «Lujan, Julio Jordan» en la lista de escribanos para el Registro del Estado Civil | *La Nación* 11/8/1888 (IA `BNA_S001197445_18880811N5437`); Registro Oficial PBA 1889 ([U1IoAQAAMAAJ](https://books.google.com/books?id=U1IoAQAAMAAJ)) | PROBADO según el asistente (sin cotejo propio) |
| 1 | Candidato y diputado por la **1.ª sección**, que incluía **Luján** (Ley 2399). | *La Prensa* 25/3 y 29/3/1891; Ley 2399 | PROBADO |
| 2 | «Jullo Jordan de Lujan» en la lista de pasajeros del Hotel de Roma, el 18/5/1891, durante el primer período de sesiones. | *La Prensa* 19/5/1891 | PROBADO que hay un Julio Jordan de Luján en ese momento |
| 3 | La moción Niño: el «diputado Jordan» acusado por el **presidente de la municipalidad de Luján** de presionar al Concejo por la elección municipal. Lo prueba cargo + lugar. | *La Prensa* 5/8/1891 | PROBADO que el diputado Jordan actuaba en la política de Luján |
| 4 | El diputado Jordan interviene con un discurso largo en el debate de la **ley de escribanos**. | *La Prensa* 26/8/1891 | PROBADO el discurso; indica oficio |
| 5 | «Escribano don Julio Jordan» recibe del PE la escribanía del Banco Hipotecario. | *La Prensa* 17/9/1891 | PROBADO que hay un escribano Julio Jordan con favor del gobierno provincial |
| 6 | «Julio Jordan» en la comisión ejecutiva de vecinos de **Luján** a favor de la candidatura Sáenz Peña (17/1/1892), y firmante como diputado del Partido Provincial (30/1/1892). | *La Prensa* 18/1/1892 y 31/1/1892 | PROBADO cada asiento por separado |

- **Qué lo blindaría (ya es PROBADO por convergencia):** un documento que diga juntas las tres cosas (diputado + Julio + escribano o Luján). Candidatos: el diploma, el dictamen de la Comisión de Poderes, la nómina de la Cámara con domicilios o el Diario de Sesiones.
- **Dato del tomo de 1892** (discurso del 5/8/1892, ver C4): «Yo creo conocer la campaña…; alli he nacido, y desde el humilde hogar de un pobre pueblo de campaña, he venido à ocupar el… cargo que hoy desempeño, y aunque establecido en esta Capital, me creo vinculado à la campaña».
  - Es coherente con un escribano de Luján que se instala en La Plata.
  - El «pobre pueblo de campaña» no tiene nombre: no sirve para fijar el lugar de nacimiento.
- **Edad:** no apareció ningún dato. La discrepancia c. 1860 / clase 1863 sigue abierta. La edad mínima para ser diputado según la Constitución de 1889 queda **PENDIENTE** de verificar en el texto.
- **¿Hubo dos Jordán en la Legislatura a la vez?** En el corpus no aparece ningún otro Jordán diputado ni senador entre 1891 y 1893.
  - «Pastor Jordán» es senador en 1898 (Barba, *Anuario IHA* 4). **No es Julio.**
  - En 1891-1893 **no aparece «Juan M. Jordán»** en contextos legislativos de *La Prensa*.
  - Ninguna mención de «el señor Jordan» de este informe se asignó a Julio sin contexto. El «Sr. Jordan» del 4/8/1891 está fijado por la frase «el diputado Jordan» de la moción; el del 25/8/1891 está dentro de la crónica de Diputados.

### Bloque B — La elección del 29/3/1891

**B1. Convocatoria. PROBADO.**
- Decreto «La Plata, Febrero 27 de 1891», firmado por Julio A. Costa (*La Prensa*, 28/2/1891).
- Texto: «Convócase al pueblo de la provincia para el domingo 29 de Marzo próximo», «…la primera Seccion, trece diputados por tres años». Se elegían senadores y diputados, sin electores.
- Original para pedir: *Registro Oficial de la Provincia de Buenos Aires* 1891, decreto del 27/2/1891.

**B2. Composición de la 1.ª sección según la ley de 1891. PROBADO.**
- Ley 2399, «Secciones electorales y aumento de representaciones legislativas»: sancionada el 25/2/1891, promulgada el 26/2/1891. *Leyes del Estado y Provincia de Buenos Aires*, Período Legislativo XXXVII, pp. 205-208. Escaneo en `fuentes/leyes_pba/1891-02-25_LeyPBA-2399_secciones-electorales.pdf`; ficha https://normas.gba.gob.ar/ar-b/ley/1891/2399/13979
- 1.ª sección: «San Isidro, San Martín, Matanza, San Fernando, Las Conchas, Morón, Merlo, Moreno, Marcos Paz, General Rodríguez, Las Heras, Campana, Luján, Navarro, Mercedes, Suipacha y General Sarmiento».
- 2.ª sección: «Pilar, Zárate, Exaltación de la Cruz, San Antonio de Areco, Baradero, San Pedro, Arrecifes, Ramallo, San Nicolás y Pergamino».
- **Respuesta: Luján, Morón y Mercedes sí estaban en la 1.ª; Pilar no.**
- La ley mantiene vigente la ley de elecciones del 23/10/1876 (n.º 1067).

**B3. Listas y partidos. PROBADO.**
- **El acuerdo (*La Prensa*, 24/3/1891).** Los comités provinciales de la Unión Cívica y del partido situacionista acordaron una lista única: «los situacionistas están representados por 33 diputados y 14 senadores, y la Union Cívica por 24 diputados y 7 senadores». Mediaron David Fernández, Emilio Mitre y Vedia y el Dr. Udaondo.
- **La lista situacionista modificada (*La Prensa*, 25/3/1891).** Diputados de la 1.ª sección: «Sebastian Pizarro, Juan E. Chiloteguy, Luis M. Doyhenard, Eduardo Saenz, Julio Jord[á]n, Cornelio E. Romero, Narciso Agüero, Tomás Ezcurra, Mariano Machado».
  - El mismo número trae la lista mixta por secciones: «1ª Seccion: Senadores—R. Arauz y doctor Enrique S. Quintana. Diputados—Sebastian Pizarro, Juan J. Castro, J. E. Chiloteguy, L. M. Doyhenard, E. Saenz, J. Jordan, C. E. Romero, N. Agüero…».
- **La lista mixta del día de la elección (*La Prensa*, 29/3/1891).** Trece nombres para trece bancas: Pizarro, Castro, A. B. Obligado, Chiloteguy, Doyhenard, Sáenz, [Juli]o Jordan, Romero, Agüero, Ezcurra, Gabino Cueli, Horacio Calderón y Mariano Machado.
- **Compañeros de banca.**
  - De la cuota situacionista: Pizarro, Chiloteguy, Doyhenard, Eduardo Sáenz (futuro presidente de la Cámara), Romero, Agüero, Ezcurra y Machado.
  - De la cuota cívica: Castro, Obligado, Cueli y Calderón.
- **Qué prueba:** Julio Jordan era un **candidato del gobierno de Costa**, no de la Unión Cívica.

**B4. Escrutinio, fraude y protestas. PROBADO como crónica.**
- *La Prensa*, 31/3/1891: «han triunfado [unánimemente] las listas mixtas, menos en La Plata y Quilmes».
- También: «en algunos partidos de la 1ª, 3ª y 4ª secciones ha sido alterada la lista por los comités locales gubernistas».
- En **Morón** hubo un enfrentamiento con muertos y heridos, y «como cuarenta» presos. Detalle a cotejar con la imagen.
- No hay cifras de la 1.ª sección: el OCR de esa línea está destruido. **PENDIENTE.**

**B5. Diplomas. PROBADO.**
- **Decreto aprobatorio** (Registro Oficial de la Provincia de Buenos Aires 1891; Google Books [xk0oAQAAMAAJ](https://books.google.com/books?id=xk0oAQAAMAAJ) y [hIpctKNqMacC](https://books.google.com/books?id=hIpctKNqMacC); mismo texto en el DS 1891, [C1E7AQAAMAAJ](https://books.google.com/books?id=C1E7AQAAMAAJ)).
  - Texto: «Apruébanse las elecciones practicadas en la primera seccion electoral el dia veintinueve de Marzo… electos Diputados los señores: Eduardo Saenz, Juan J. Castro, Sebastian Pizarro, Antonio Obligado, Luis M. Doyhenard, Horacio Calderon, Gabino Cueli, Cornelio E. Romero, Tomás Escurra, José V. Martinez, Luis Lacasa, **Julio Jordan** y Narciso Agüero».
  - Lo verifiqué yo en los fragmentos del buscador de Google Books.
  - **Corrección:** mi lectura del OCR de *La Prensa* daba «Luis Lava[…]»; es **Luis Lacasa**.
- Lo que sigue es la lectura previa por *La Prensa*, que queda como segunda fuente:
- *La Prensa*, 28/4/1891: la Comisión de Poderes aconsejó aprobar «las elecciones practicadas en la primera sección electoral el día 29 de Marzo ppdo.».
- Diputados electos del proyecto de resolución, art. 1: Eduardo Sáenz, Juan J. Castro, Sebastián Pizarro, Antonio Obligado, Luis M. Doyhenard, Horacio Calderón, Gabino Cueli, Cornelio E. Romero, Tomás Ezcurra, José V. Martínez, **«Julodordas»** y **«Marco Ag0er»** (OCR).
  - Lo último es, con toda probabilidad, **«Julio Jordan y Narciso Agüero»**; el decreto lo confirma.
  - Falta un nombre, que es Luis Lacasa.
- **Sustituciones.** El dictamen explica que la elección dio por resultado que fueran electos por la 1.ª sección «Señores José V. Martinez y Luis La[casa]» «en vez de los Sres. Juan E. Chiloteguy» y otro nombre perdido.
  - Es decir: dos candidatos de la lista mixta fueron reemplazados, por las alteraciones de los comités locales que cuenta *La Prensa* del 31/3.
  - **Julio Jordan no fue uno de los reemplazados: sobrevivió a la alteración.**
- Extracto con números de línea en `fuentes/la-prensa_ocr/1891-04-28_LaPrensa_comision-de-poderes.txt` (líneas 5466-5476 y 5624-5646).
- La noche anterior habían «cesado en su mandato 26 diputados».
- El juramento y la elección de autoridades estaban previstos para el 30/4 (*La Prensa*, 30/4/1891).
- La Biblioteca del Senado da la incorporación el 28/4/1891. El desfase con el 30/4 es **PENDIENTE**: puede ser aprobación de diplomas el 28 y juramento el 30.
- Hay una protesta sobre actas de Morón y otros partidos, ilegible.

**B6. Mandato. PROBADO, con cálculo HIPÓTESIS FUERTE.**
- Ley 2399, art. 4: la 1.ª sección elige diputados «por tres años».
- Constitución de 1889, art. 65: «El cargo de diputado durará tres años, pero la cámara se renovará por terceras partes cada año». Fuente: *Constitución nacional y constituciones provinciales vigentes*, 1898, pp. 44-47, https://archive.org/details/constitucinnaci00argegoog
- Las elecciones eran el último domingo de marzo (art. 78) y las sesiones ordinarias iban del 1/5 al 31/8 (art. 79).
- **Sin intervención, el mandato vencía con la renovación de 1894**: elección de fines de marzo e incorporación de los sucesores hacia fines de abril de 1894. **El cese del 25/7/1893 se anticipó unos nueve meses.**

### Bloque C — Dentro de la Cámara (28/4/1891 a 25/7/1893)

**Numeración de períodos. Corrección de una hipótesis del encargo.**
- La regla «período = año − 1872» **es falsa para el siglo XIX**:
  - la compilación oficial titula «PERIODO LEGISLATIVO XXXVII — AÑO 1890-1891»;
  - las leyes de prórroga de sesiones son la 2419 (período **XXXVIII**, 1891) y la 2467 (período **XXXIX**, 1892);
  - la 2508 (período XLI) es de 1894.
- Por lo tanto **1891 = XXXVIII, 1892 = XXXIX y 1893 = XL**, con numeración que arranca en 1854.
- En el sitio de la Cámara, 1946 es el período 90 y 1991 el 119. La numeración del siglo XX salta por los cierres de la Legislatura, así que no sirve proyectarla hacia atrás.
- **No se pudo probar ninguna URL** del tipo `diario19NN.pdf` / `diario38NN.pdf`: el servidor `intranet.hcdiputados-ba.gov.ar` está bloqueado en esta red.
- El listado público de la página `libros` (1.403 diarios) **empieza el 8/5/1946**. 1891-1893 no está en línea, como ya había dicho la Dirección de Información Legislativa.

**C1. Autoridades. PROBADO por las firmas de las leyes; los cargos exactos, PENDIENTE.**

| Período | Quién firma por Diputados (n.º de leyes) | Observaciones |
|---|---|---|
| Hasta abril de 1891 | Máximo Portela | *La Prensa* 28/4/1891: «actual presidente» |
| 1891 (desde mayo) | Benjamín C. González (2403, del 15/5; y 2423-2426, de septiembre) y **Eduardo Sáenz** (2404 en adelante) | Sáenz firma de forma continuada desde el 19/5/1891 |
| Verano 1891-92 | Eduardo Sáenz | Hasta la 2453 (3/2/1892) |
| 1892 | **Casimiro Villamayor (h.)** (2457-2458 de junio, 2467-2481 de agosto a diciembre); Nicasio V. Carbonell (2463, sanción del 30/5/1892); **Julio Llanos** (2459, julio; 2482-2483, diciembre) | |
| Verano 1892-93 | Villamayor (2485, 2488) y Julio Llanos (2489-2494) | |
| 1893 | Eduardo Sáenz (2495, sanción del 29/5/1893) | *La Prensa* 24/7/1893: «El presidente de la Cámara señor Llanos». *La Prensa* 26/7/1893: la sesión del 25/7 la preside «el señor Carbonell» |

- Por el Senado firman Víctor del Carril (vicegobernador), Guillermo Doll y una vez Carlos Arias.
- **Lectura:** Wikipedia (Sáenz 1891-92, Villamayor 1892-93, Llanos 1893-94) acierta a grandes rasgos. Pero las firmas alternan, seguramente entre presidente y vicepresidentes en ejercicio, y en 1893 firma Sáenz y preside Carbonell.
- La planilla oficial de autoridades está en el Diario de Sesiones (elección del 30/4/1891 y de cada mayo). **1891 y 1892: PENDIENTE de transcribir.** En 1892 Villamayor fue electo presidente el 28/4 (ver C5).
- **1893, PROBADO** (DS 1893, 28/4/1893, p. 15 impresa / PDF p. 20):
  - presidente provisorio: Villamayor, 20 votos contra 10 de Carbonell;
  - presidente: **Julio Llanos**, con 45 votos;
  - vicepresidente 1.º: **Nicasio B. Carbonell**, con 44;
  - vicepresidente 2.º: **Facundo B. Quiroga**, con 45.

  Explica por qué Carbonell presidió la sesión del 25/7/1893.
- **Composición política:** por el pacto, **33 diputados situacionistas y 24 cívicos** entre los electos en 1891. El bloque mayoritario del Partido Provincial de enero y marzo de 1892 se ve en las firmas del Bloque C3.

**C2. Comisiones.**
- **1893: PROBADO.** DS 1893 ([51E7AQAAMAAJ](https://books.google.com/books?id=51E7AQAAMAAJ)), integración de comisiones de mayo de 1893: «Primera de Hacienda — Presidente Sr. Alejandro Calvo. Secretario Dr. Domingo De María. Vocal Sr. Julio Jordan. Sebastian Pizarro. Tomas B. Pita». Verificado en el fragmento del buscador y ahora en el tomo completo: la nómina se leyó el **5/5/1893** (p. 21 impresa / PDF p. 26; Jordán aparece primero) y se repitió con los cargos el 19/5/1893 (PDF p. 38).
- **1891: PROBADO. Comisión de Reglamento.** DS 1891, sexta sesión ordinaria del 22/5/1891, p. 96 impresa (PDF p. 103). Tras la reforma del reglamento se dio cuenta de «la organizacion definitiva de las Comisiones». La de Reglamento la integran «Delfor del Valle, Máximo Portela, Eduardo Arana, Ireneo Collado y Julio Jordan». Jordan estaba ausente con aviso ese día (PDF p. 101).
- **1892: PROBADO. Comisión Segunda de Legislación.** DS 1892, tercera sesión ordinaria del 10/5/1892, p. 22 impresa (PDF p. 29): «Eduardo Saenz, Horacio Calderón, Julio Jordan, Agustín Battilana, Leopoldo R. Casal».
  - Es la comisión que en 1891 había despachado su propio proyecto de escribanos, con Muzlera, Calderón, Ugalde y Basavilbaso.
  - Le tocaban materias de su oficio, como el Registro de la Propiedad y la justicia de paz.
- Lo que sigue es el barrido previo en prensa, que había dado cero:
- En los 564 números de *La Prensa* no hay ninguna nómina de comisiones de Diputados legible con Jordan.
- Las crónicas de mayo de 1891, 1892 y 1893 están muy incompletas: hay 10, 12 y 21 números de esos meses.
- Se resuelve con el Diario de Sesiones de la sesión de integración de comisiones de cada mayo.

**C3. Proyectos y documentos que firmó.**
- **30/1/1892, PROBADO.** Ultimátum colectivo de la mayoría de la Cámara al diputado **Tomás M. Márquez**, que se había separado del Partido Provincial: «Esa renuncia implica á nuestro juicio el deber moral de abandonar la [representación]…». Firman Casimiro Villamayor (h.), Benjamín C. González, Cornelio E. Romero, Liborio Muzlera, **Julio Jordan**, L. M. Doyhenard y otros (*La Prensa*, 31/1/1892).
- **24/3/1892, PROBADO.** Felicitación a **Roque Sáenz Peña** por su elección de senador nacional por la Asamblea Legislativa, y respuesta de él a «Señores Eduardo Saenz, Nicasio [V.] Carbonell, Cornelio E. Romero, Casimiro Villamayor (hijo), Cárlos Monsalve, Benjamin C. Gonzalez… **Julio Jordan**, Liborio Muzlera…». La carta dice «de cuyo honorable cuerpo son ustedes dignos representantes» (*La Prensa*, 25/3/1892).
- **Proyectos de ley de su autoría.** Fuente: fragmentos del buscador de Google Books, cotejar en página completa.
  - **1891, proyecto Collado–Jordán, PROBADO.** «la Comision de Legislacion ha estudiado el proyecto de los señores Diputados Collado y Jordan, estableciendo los requisitos para optar al titulo de Escribano público; y… os aconseja su sancion con las siguientes modificaciones» (DS 1891, [C1E7AQAAMAAJ](https://books.google.com/books?id=C1E7AQAAMAAJ)).
    - **Tomo completo, fechas corregidas** (ver corrección 14):
      - **Presentación: 2/6/1891.** Novena sesión ordinaria, pp. 134-135 impresas (PDF pp. 141-142). El proyecto tiene diez artículos y lo firman «Ireneo E. Collado-Julio Jordan».
      - Art. 1: «Para optar el título de Escribano Público, se requiere ser ciudadano argentino, haber cumplido veintidos años, haber practicado dos años en una escribanía o estudio de abogado y gozar de buena reputacion».
      - Art. 6: ejercicio libre de la profesión, sin otro requisito que dar cuenta a la Suprema Corte.
      - Art. 7: «Queda suprimida la rúbrica de los Jueces de subalternos» en los cuadernos de los protocolos, «reemplazada por el sello de la Cámara respectiva»; «en la campaña la rúbrica corresponderá á los Jueces de Paz».
    - **Despacho:** entra el 30/6/1891 (p. 238 impresa; PDF p. 245). La Comisión 2.ª de Legislación aconseja sancionarlo «con modificacion».
      - El texto del despacho está en la sesión del 24/7/1891, pp. 351-352 impresas (PDF pp. 358-359). Lo firman L. Muzlera, Horacio Calderón, A. Ugalde y Felipe Basavilbaso, con la nota «Articulos 6 y 7, suprimidos».
      - En la página hay dos fechas de despacho, «Junio 20 de 1891» y «Junio 30 de 1891», y las columnas del OCR se mezclan. La del 20/6 parece ir con el texto modificado de este proyecto, que trae el examen ante la Suprema Corte. Así, el dato del asistente puede ser correcto. **Cotejar con la imagen.**
    - **Debate en particular: 25/8/1891**, con el discurso de estreno de Jordan (ver C4).
  - **29/5/1891, escribanía anexa al Banco de la Provincia. Autoría PENDIENTE.** Ese día entró un proyecto: «Créase una escribanía de registro anexa al Banco de la Provincia de La Plata». En ella pasarían los protestos de letras del Banco y otros actos (PDF p. 137, p. 130 impresa). El OCR no deja ver la firma, y Jordan estaba ausente con aviso. Lo anoto por la afinidad con el cargo que obtuvo en septiembre de 1891 en el **Banco Hipotecario**, que es otra institución.
  - **30/12/1891, PROBADO. Pedido de sesiones extraordinarias.** Firma con otros senadores y diputados el pedido al presidente, «haciendo uso de la facultad que les confiere el artículo 81 de la Constitucion», para tratar el proyecto que prorroga «el plazo fijado en los artículos 11 y 18 de la Ley de Julio del corriente año sobre el Banco Hipotecario». Tercera sesión extraordinaria, p. 923 impresa (PDF p. 932). Firmas: «…Cutiellos - Pizarro - Jordan - Lacasa - Monsalve».
  - **3/5/1892, PROBADO. Impuestos sin multa.** Primera sesión ordinaria, presidida por Villamayor, pp. 13-15 impresas (PDF pp. 20-22). Sumario: proyecto «firmado tambien por varios y fundado por el señor Diputado Jordan para cobrar sin multa hasta fines del corriente mes los impuestos de Contribucion Directa y Patentes». Se rechazó tratarlo sobre tablas y pasó a comisión.
    - Jordan: «Hace un momento, cambiando ideas en antesalas, con algunos señores Diputados, indiqué la conveniencia de presentar el proyecto…».
  - **1893, Hermanas de los Pobres, PROBADO.** Proyecto para acordar a la sociedad «Hermanas de los Pobres» de la ciudad de Luján «la suma de 10.000 pesos para la construccion de un hospital». Firmantes, verificados en el tomo completo: Jordan, Narciso Agüero, Luis Lacasa, José V. Martínez y Cornelio E. Romero (DS 1893, [51E7AQAAMAAJ](https://books.google.com/books?id=51E7AQAAMAAJ)).
    - **Tomo completo:** se presentó y fundó el **19/5/1893**, quinta sesión ordinaria, pp. 31-32 impresas (PDF pp. 36-37).
      - Art. 1: «diez mil pesos moneda nacional, con destino á la construccion de un hospital», pagaderos en cuotas mensuales de dos mil pesos.
      - Firmas: «Julio Jordan-Narciso Agüero-Luis Lacasa-José V. Martinez-Cornelio E. Romero».
    - **El discurso:** «Lujan, declarado recientemente Ciudad por decreto del P. E., es una de las poblaciones mas importantes del Oeste de la Provincia. A un núcleo de casi 20.000 almas…». Cuenta que la sociedad es persona jurídica y «dueña… de una manzana de tierra que le ha sido donada expresamente para que construya allí un hos[pital]».
    - **Destino:** pasó a la Comisión Primera de Hacienda, la suya.
    - **Resultado: sin despacho.** No vuelve a aparecer en el tomo antes del 25/7/1893. Murió con el cierre de la Legislatura.
    - **Ojo:** la manzana ya estaba donada en 1893. No encaja con «En 1896, don Julio Jordán donó una manzana» (Udaondo, abajo). O la donación de 1893 era de otro, o Udaondo fecha mal: a cotejar.
    - *Frente nuevo*: Udaondo, *Reseña histórica de la villa de Luján* (1939, [pLUJAQAAIAAJ](https://books.google.com/books?id=pLUJAQAAIAAJ), sin vista) dice: «En 1896, don Julio Jordán donó una manzana para edificar el hospital» de las Hermanas de los Pobres.
  - **1893, contadores públicos, PROBADO** (cotejado en el tomo completo). Décima tercera sesión ordinaria del **14/7/1893**, pp. 179-180 impresas (PDF pp. 193-195). Sumario: «El señor diputado Jordan funda un proyecto determinando las funciones de los contadores públicos».
    - Se apoya en el art. 3468 del Código Civil: las cuentas particionarias deben recaer en peritos, pero «son frecuentes los casos en que las cuentas particionarias son hechas por personas que no tienen título suficiente».
    - Exige que los contadores tengan domicilio real en la provincia.
    - Pasó a comisión («Apoyado»). No hay despacho antes del cierre.
    - **Observación, sin juicio:** en el mismo discurso elogia las leyes «que impiden la acumulacion de empleos, que establecen la incompatibilidad de unas funciones con otras». Lo decía siendo a la vez diputado y escribano del Banco Hipotecario por concesión del PE (F4).
- **Observación:** firma una y otra vez con **Luis Lacasa**, Agüero, Martínez y Romero, sus compañeros de la 1.ª sección.

**C4. Intervenciones en el recinto.**
- **4/8/1891, moción Niño. PROBADO como crónica; cotejar.**
  - Sesión presidida por Sáenz, con los ministros Ortiz de Rozas y Acuña (*La Prensa*, 5/8/1891).
  - Niño leyó en la Cámara «en un diario de Lujan y en otro de la capital federal, una exposicion presentada por el presidente de la municipalidad de aquel partido al comisario local». De esa exposición surgía que «el diputado Jordan, en compañía de otras personas, trató de obligar á los concejales á aprobar la eleccion municipal últimamente verificada, cuando el Concejo había resuelto aplazar por 24 horas su aprobacion, de acuerdo con la ley orgánica».
  - **Jordan:** «Voy á esperar el resultado de la votacion: si la cámara cree que debo dar explicaciones las daré con muchísimo gusto; si, por el contrario, resuelve que no, y el señor [diputado] lo desea también, tendré verdadero placer en dárselas».
  - Villamayor: «Pero no aquí». Hablaron Botet y Muzlera; Muzlera anunció su voto en contra.
  - Titular: «MOCION DEL SEÑOR NIÑO Y RECHAZO».
  - Otro fragmento, cortado por el OCR: «…[dip]utado Jordan iba á un acto legal…».
  - **Frente nuevo:** la elección municipal de Luján de 1891 y la exposición del presidente municipal al comisario. Ver Anexo B.
- **25/8/1891, ley de escribanos. PROBADO el discurso; el contenido exacto, a cotejar.**
  - Crónica de Diputados, sesión presidida por Sáenz (*La Prensa*, 26/8/1891).
  - El miembro informante, Calderón, sostuvo que era «incompatible con la responsabilidad de la profesion el establecimiento de escribanos volantes».
  - «El Sr. Jordan pronunció un extenso discurso sosteniendo [los artículos] del proyecto originario, suprimidos por la comision, y por los que se establece que los escribanos de la Provincia podrán ejercer libremente su profesion y que la rúbrica de los jueces de subalternos será sustituida…».
  - En el mismo número aparece «Los concursados ó fallidos no rehabi[litados]», que coincide con el texto del art. 8 de la Ley 2444.
  - **Qué prueba:** Julio intervino en defensa del ejercicio libre de la profesión. Hay que leer el discurso entero para entender su posición; llama la atención en el titular de un registro.

- **El tomo completo de 1891 confirma y amplía lo anterior.**
  - **4/8/1891, episodio de Luján. PROBADO.** Sexta sesión ordinaria, pp. 388-396 impresas (PDF pp. 395-403). El asistente daba pp. 391-393: cae dentro del tramo.
    - **El documento:** exposición fechada «Lujan, Julio 29 de 1891», firmada por **Jacinto Sein, presidente del Concejo Deliberante**, y dirigida al comisario Hermenegildo Montoya.
    - **El Concejo:** nombra a los concejales Dr. Octavio Chaves, Juan Pizarro, Juan T. López, José C. Ramírez, Enrique Soroskinski y Emilio Miranda. Ortografía según el OCR.
    - **Quiénes acompañaron a Jordan:** «se presentó á la casa municipal el Diputado Provincial señor Julio Jordan, acompañado de los individuos siguientes: Mariano Palacios, Edelmiro Palacios, Luis Palacios, Julian Pavon, Saturnino Gonzalez, Sinforiano Gonzalez, Gregorio Correa, Tomas Leal…».
    - **Lo que le imputa la exposición:** Jordan respaldó la protesta de un señor del Águila contra el aplazamiento de la aprobación de la elección y desoyó los llamados al orden. Algunos acompañantes sacaron cuchillos y otro grupo ocupó la Secretaría. Es la versión del Concejo, parte interesada.
    - **La carta de Jordan:** ese mismo día había publicado una carta en *La Nación* anunciando una acusación criminal contra la autoridad municipal de Luján. Un diputado la describe: «se ha publicado hoy en el diario La Nacion una carta en la que anuncia el señor Diputado Jordan que ha procedido á entablar una acusacion criminal contra la autoridad municipal de Lujan».
    - **La moción y el debate:** la moción de Niño decía «La Cámara invita al Diputado señor Jordan á dar explicaciones verbales…». Hablaron Niño, Muzlera, Botet, Lamela, Olivera («Esto es la inquisicion») y Obligado. La moción fue rechazada.
    - **Las palabras de Jordan en esa sesión**, que no son un discurso sino seis intervenciones breves:
      - «Nunca crei, señor Presidente, que un incidente de la indole de este fuera á ser objeto de una sesion de la Cámara».
      - «Me parece que esta es, para abreviar, una nota cómica, de las que abundan, por desgracia en la Legislatura… ofrezco á la Honorable Camara todas las explicaciones que quiera… seguro de que voy a justificar mi actitud en esa emergencia».
      - «Voy a esperar el resultado de la votacion…».
    - **Fecha de los hechos:** la sesión del Concejo fue el 28/7/1891 («en el dia de ayer»), para el escrutinio de la elección municipal del domingo 26/7/1891.
    - La exposición nombra a unos cincuenta acompañantes y a un secretario del Concejo, Daniel R. Visillac.
    - **Transcripción completa** con las columnas separadas: `fuentes/ds_diputados/DS1891_04-08-1891_episodio-Lujan_transcripcion-completa.md`.
    - **Frente nuevo:** Jacinto Sein y el juicio criminal anunciado por Jordan. Ver Anexo B.
  - **25/8/1891, discurso de estreno. PROBADO; la fecha deja de estar PENDIENTE.** Primera sesión ordinaria, pp. 457-459 impresas (PDF pp. 466-468).
    - Empieza: «Alguien ha dicho, señor Presidente, al hablar por primera vez en un parlamento que venía modesta y graciosamente á hacer su debut; y si bien yo no creo lo mismo, porque no soy artista ni jamás he hecho comedia…». Niño lo interrumpe: «Hará tragedia el señor Diputado».
    - Sigue: «…necesito recurrir á la bondad de mis honorables colegas para hablar por primera vez en este recinto».
    - Insiste en mantener los arts. 6 y 7 de su proyecto: «Declaro que no conozco las razones de la Comision para aconsejar á la Cámara esta supresion». Invoca el libre ejercicio de las profesiones en la Constitución nacional y la provincial: «Solo la de escribano carece de esta franquicia».
    - En el mismo debate, sobre los testigos: «El escribano está obligado á conocer los testigos…». Calderón le contesta como miembro informante.
    - La crónica de *La Prensa* del 26/8/1891 coincide.
- **1892 (tomo completo). PROBADO.**
  - **Justicia de Paz rentada.** Primera intervención en el debate el 26/7/1892 (PDF p. 169). El discurso es del **5/8/1892**, segunda sesión ordinaria, pp. 207-213 impresas (PDF pp. 214-220).
    - Se alinea con «los hombres que mas genuinamente» representan a la campaña contra el «centralismo mas absoluto».
    - Se presenta así: «Yo creo conocer la campaña, señor Presidente; alli he nacido, y desde el humilde hogar de un pobre pueblo de campaña, he venido à ocupar el para mi honrosísimo cargo que hoy desempeño, y aunque establecido en esta Capital, me creo vinculado à la campaña».
    - Mociona que el sueldo de los jueces de paz no sea «menor de doscientos pesos ni superior de quinientos».
    - **Dato biográfico:** se declara nacido en la campaña y establecido en La Plata. Ver F3, sobre su domicilio, y el Bloque A, sobre el lugar de nacimiento.
  - **9/9/1892.** Tercera sesión de prórroga, p. 311 impresa (PDF p. 318). En la votación del artículo sobre el juez de paz rentado, Jordan pide «que la votacion se haga nominalmente». Se rechaza.
  - **7/10/1892.** Séptima sesión de prórroga, p. 361 impresa (PDF p. 368): «Por respeto à la H. Cámara, hago mocion para que se levante la [sesión]».
  - **8/11/1892.** Primera sesión extraordinaria, p. 446 impresa (PDF p. 451). Propone cambiar el día de una sesión especial («podria ser el jueves porque el viernes es fiesta»). El ministro de Obras Públicas acepta la modificación.

- **1893 (tomo completo). PROBADO.**
  - **16/5/1893.** Muere el senador Francisco Ramos Mejía. Hurtado mociona levantar la sesión; Jordan propone «que la Cámara se ponga de pié en señal de condolencia; que no levante la sesion». Se vota primero la de Hurtado, que se aprueba (PDF p. 33).
  - **19/5/1893.** Funda el proyecto de las Hermanas de los Pobres (C3).
  - **20/6/1893.** Debate de la ley de Justicia de Paz, p. 87 impresa (PDF p. 102). Se aprueba por 20 votos la moción de Sáenz de discutirla por capítulos. Lacasa pide que conste su voto en contra y Jordan agrega: «Pido igualmente que se haga constar tambien en contra, el mio». Por el orden del acta, la constancia se refiere a esa moción: HIPÓTESIS FUERTE.
  - **23/6/1893.** Pide permiso para retirarse de la sesión (C6).
  - **14/7/1893.** Funda el proyecto de contadores públicos (C3).

**C5. Votaciones nominales. 1891-1893: PROBADO** (en los tres tomos completos).
- En la Cámara casi todo se votaba por signos, «se vota y resulta afirmativa», sin nombres. En los dos tomos hay muy pocas votaciones nominales. Estas son las que nombran a Jordan o lo dejan afuera:

| Fecha | Asunto | Voto de Jordan | Resultado | Fuente |
|---|---|---|---|---|
| 7/7/1891 | Minuta de comunicación del diputado Lamela tras la interpelación al ministro de Gobierno por abusos policiales. La Cámara se daba por satisfecha con las explicaciones; Llanos la llamó un «voto de aliento al Poder Ejecutivo» | **Afirmativa**, con la mayoría oficialista (Agüero, Muzlera, Llanos, Carbonell, Márquez, Villamayor…). En contra: Niño, Calderón, Botet, Obligado, Del Valle, Acevedo y otros | Sancionada, 39 contra 20 | DS 1891, pp. 291-292 impresas (PDF pp. 298-299) |
| Noviembre de 1891 | Impuesto mobiliario, en general | **No figura** en ninguna de las dos listas: ausente | 26 contra 16 | DS 1891, PDF p. 889 |
| **23/3/1892** | **Asamblea Legislativa: elección de senador nacional en reemplazo de Dardo Rocha** | **Por Roque Sáenz Peña** | Roque Sáenz Peña, 51 votos; Mitre 8; José María Gutiérrez 4; Quintana 3; Lastra 1; del Valle 1; Rocha 1 | DS 1891, segunda sesión de Asamblea (PDF p. 995) |
| 28/4/1892 | Elección de presidente de la Cámara | **Por Casimiro Villamayor (h.)**, que resultó electo | Villamayor electo; Eliseo Acevedo, candidato de la minoría | DS 1892, segunda sesión preparatoria (PDF p. 14) |
| 28/4/1893 | Presidente provisorio de la Cámara | 1.ª vuelta: **por Romero**. Desempate: **por Carbonell**, igual que Lacasa, Pita, Ferrando, Muzlera y Basavilbaso | Villamayor, 20 votos; Carbonell, 10 | DS 1893, pp. 14-15 impresas (PDF pp. 18-20) |
| 25/7/1893 | Declaración contra el decreto nacional del 20/7 que intervenía el Banco de la Provincia | **No consta**: votación por signos. Estaba presente al abrir | «afirmativa de 32 votos» | DS 1893, p. 213 impresa (PDF p. 228) |

- **Sobre la fecha de la Asamblea.** La cabecera impresa dice «23 DE MARZO DE 1891». Es una errata, y la fecha real es 1892, por tres razones:
  - el acta está encuadernada después de la sesión del 15/2/1892;
  - reemplaza a Rocha, «cuyo periodo termina el 30 de Abril próximo»;
  - *La Prensa* del 25/3/1892 publica la respuesta de Roque Sáenz Peña a los diputados que lo felicitaron, entre ellos Jordan.
- La regla 4 del proyecto pide la fecha de la cabecera. Acá la cabecera se contradice con el cuerpo y con la prensa, y por eso la corrijo de forma explícita.
- **Qué resuelve:** en 1892 Jordan votó por **Roque**, no por Luis Sáenz Peña. Es un indicio fuerte de que la comisión de vecinos de Luján del 17/1/1892 trabajaba por Roque. Pasa a **HIPÓTESIS FUERTE**: el OCR de *La Prensa* sigue sin dejar leer el nombre de pila.

**C6. Asistencia y licencias.**
- Presente el 4/8/1891, el 25/8/1891 y el **16/8/1893** (ver E3).
- **Licencias, PROBADO.**
  - 1892: «Se concede licencia á los señores diputados Julio Jordan y Angel Leanes para faltar el primero á seis sesiones y á diez el segundo» (DS 1892, [2lA7AQAAMAAJ](https://books.google.com/books?id=2lA7AQAAMAAJ)).
  - Junio de 1893 (p. 107 según el asistente): «Retirado el señor Diputado Jordan ¿cuántos quedan? SR. PRESIDENTE—Cuarenta y un señores Diputados. Se va á votar si se acuerda la licencia pedida por el señor Diputado Jordan. —Así se hace, y resulta afirmativa» (DS 1893).
  - **Resuelto con el tomo completo: fue un permiso para retirarse de esa sesión, no una licencia larga.** Sesión del 23/6/1893, pp. 105-107 impresas (PDF pp. 120-122), durante el debate de la ley de Justicia de Paz.
    - Niño pide retirarse por indispuesto. Jordan: «Yo tambien pido licencia: tengo necesidad de retirarme». Lacasa alega enfermos en su casa. Ugalde anuncia que votará contra todas las licencias.
    - Las licencias se votan y aprueban. Más adelante, Villamayor: «El señor Diputado Jordan… me ha dado los motivos que tuvo para solicitar licencia para ausentarse, motivos privados, poderosos, que requieren su inmediata presencia en su casa». Pide reconsiderar la votación, que se vuelve a aprobar.
    - Por qué se votó dos veces no está claro en el texto: puede que la primera aprobación no se hubiera computado. Lo importante es que **la duración era el resto de esa sesión**.
    - **Consecuencia:** el dato ya no sirve para suponer una ausencia en julio. De hecho estuvo presente el 11/7, el 14/7, el 21/7 y el **25/7/1893**.
- **Asistencia de 1893, PROBADO** (listas de presentes y ausentes de las 20 sesiones del 25/4 al 25/7/1893):
  - **Presente en 16:** 25/4, 28/4, 1/5, 9/5, 12/5, 16/5, 19/5, 30/5, 6/6, 16/6, 20/6, 23/6, 11/7, 14/7, 21/7 y **25/7**.
  - **Ausente sin aviso en 3:** 5/5, 23/5 y 2/6.
  - **Ausente con aviso en 1:** 4/7.
  - Estar en la lista de presentes es estar al abrir la sesión, no hasta el final.
- **Tomos completos de 1891 y 1892. PROBADO.**
  - **Licencia de diciembre de 1892.** Tercera sesión extraordinaria del 2/12/1892, presidida por Llanos (PDF p. 478). Se le concede faltar a seis sesiones, como dice la frase ya citada.
    - Su nota dice: «Teniendo necesidad de ausentarme de esta capital», pide licencia «durante un mes». El OCR lee la firma «Julho Jordan».
    - La nota siguiente, que habla de «ausentarme al campo» por «diez de sus sesiones», es la de Leanes. No hay que confundirlas.
  - **Con licencia:** 6/12/1892 (PDF p. 484) y 16/12/1892 (PDF p. 502).
  - **Ausente con aviso:** 22/5/1891 y 29/5/1891 (PDF pp. 101 y 137), 1/7/1892 (PDF p. 107) y 19/8/1892 (PDF p. 237).
  - **Ausente** en la votación del impuesto mobiliario de noviembre de 1891 (ver C5).
  - **Presente en las sesiones preparatorias:** 30/4 y 1/5/1891 (PDF pp. 16 y 18), y 28/4/1892, cuando vota en la elección de presidente.
  - El resto de las apariciones son listas de presentes: ver `fuentes/ds_diputados/indice_menciones_Jordan_DS1891.txt` y `…DS1892.txt`. **No hice el conteo de asistencia sesión por sesión**: queda como tarea mecánica.
- Presente en la Asamblea Legislativa de apertura del 1/5/1893: DS del Senado 1893 ([314lAQAAIAAJ](https://books.google.com/books?id=314lAQAAIAAJ)), según el asistente.

**C7. Temas de su interés.**
- Luján: la moción Niño.
- Notariado: Ley 2444.
- Registro de la Propiedad: leyes 2425, 2446 y 2494.
- Legisladores: Ley 2404, que excluye de beneficios de la ley de 1882 los cargos de hasta tres años.
- Mercedes: Ley 2407, terreno escolar.
- Campaña y municipios: Justicia de Paz rentada (1892).
- Contribuyentes: cobro sin multa de Contribución Directa y Patentes (1892).
- Banco Hipotecario: pedido de extraordinarias del 30/12/1891.
- Su papel en estas leyes, salvo la 2444, es **PENDIENTE**.

### Bloque D — Las leyes del período

**D1. Nómina completa. PROBADO, salvo lecturas de fecha marcadas como OCR.**
- Entre el 28/4/1891 y el 25/7/1893 la Legislatura sancionó **93 leyes: de la 2403 a la 2495**.
- La 2401 y la 2402 se promulgaron el 18/4/1891, antes de su incorporación.
- La 2496 se promulgó el 2/6/1894, con otra Legislatura.
- Tabla completa en la sección 4 y en `fuentes/tabla_leyes_PBA_2403-2495.csv`.
- **Por año:** 47 leyes en 1891 (2403-2450), 34 en 1892 (2451-2484) y 11 en 1893 (2485-2495). De las de 1893, **diez se sancionaron en enero y febrero, en sesiones de prórroga o extraordinarias, y solo una, la 2495 (29/5/1893), en el período ordinario de 1893**.
- **Corrección importante para el capítulo:** la Legislatura de 1893 estuvo prácticamente paralizada desde mayo. Las crónicas de julio de 1893 hablan de obstrucción en el Senado provincial.

**D2. Las de mayor peso.** Temas confirmados en la fuente; el resto de la lista orientativa del encargo no se confirmó.
- **Crisis bancaria:**
  - 2435, promulgada el 17/10/1891: «Aceptación de las bases de la ley nacional 2789 y nuevo régimen del Banco de la Provincia».
  - Banco Hipotecario: 2406, 2413, 2431, 2440 y 2490. La 2490, del 3/2/1893, trata el pago en bonos de servicios adeudados y la cancelación de la deuda con el Banco de la Provincia.
- **Presupuesto y supresión de partidas** (ajuste de la crisis): 2412, 2443, 2454-2456, 2457-2458, 2484 y 2487.
- **Impuestos:** contribución directa, patentes, papel sellado, renta de títulos y plazos (2408, 2418, 2433, 2448-2453).
- **Municipios y nuevos partidos:** General Belgrano (2416), Saavedra (2421), General Paz (2427), General Alvarado (2428), General Pinto (2437), Pehuajó (2460) y Colón (2474).
- **Régimen electoral:** reapertura del padrón (2426, 2469) y padrón de extranjeros (2429).
- **Justicia:** feria judicial (2430) y supresión del fiscal de Cámaras con creación de juzgados (2462).
- **Educación:** escuelas de agricultura (2470), Escuela Normal (2492) y aumento a docentes (2493).
- **Langosta:** 2442 y 2481.
- **Ferrocarriles:** rescisión de Gianolla (2472).
- **Papel de Julio en cada una:** **PENDIENTE**, salvo la 2444.

**D3. Escribanos y registros. PROBADO el texto de la ley; su papel, HIPÓTESIS FUERTE.**
- **Ley 2444.** Sancionada el 30/10/1891 («a los treinta días del mes de octubre de mil ochocientos noventa y uno») y promulgada el 17/11/1891. Firman Guillermo Doll y Eduardo Sáenz; refrenda el ministro Juan N. Acuña.
- Contenido:
  - art. 1: título de escribano para ciudadanos de 22 años con tres años de práctica;
  - arts. 2-6: matrícula y examen ante la Suprema Corte;
  - art. 7: los abogados obtienen el título sin examen;
  - art. 8: inhabilidades;
  - art. 9: encadenamiento de escrituras por número de orden;
  - art. 10: sello con nombre y profesión;
  - **art. 11**: «Los escribanos de registro que actúen fuera del Departamento Judicial de la [Capital?], remitirán anualmente al Archivo General de los Tribunales… copia simple y autorizada… de los protocolos del año anterior».
- **El art. 11 tocaba directamente al Registro N.º 1 de Luján.**
- **Origen: el proyecto Collado–Jordán** (ver C3). Tiene la misma materia, «requisitos para optar al título de escribano», y el índice de *Acuerdos* de la SCBA de 1892 registra una «Ley estableciendo los requisitos para optar al título de Escribano». Que la Ley 2444 sea ese proyecto, modificado por la comisión, es **HIPÓTESIS FUERTE, casi probado**. Se cierra con el DS del 30/10/1891.
- Escaneo y OCR completo: `fuentes/leyes_pba/1891-10-30_LeyPBA-2444_titulo-escribano*`.
- *La Prensa* del 4/6/1891 menciona un despacho de «la comision primera de [legi]slacion de la Cámara de diputados, relativa á los proyectos presentados ante ella sobre nombramiento y honorarios de los escribanos». Es el antecedente del trámite.
- Leyes 2425, 2446 y 2494, sobre el Registro de la Propiedad (Ley 2378): en el oficio de Julio. Papel **PENDIENTE**.

**D4. Juicios políticos, interpelaciones y conflictos con Costa.**
- El conflicto mayor de 1893 es entre el gobernador y el gobierno nacional, no entre la Cámara y Costa.
- El 25/7/1893 la Cámara sancionó una minuta de «excitación á la representación del Congreso» contra los decretos del PE Nacional.
- En 1891 los ministros asistían a la Cámara (4/8/1891). No apareció ningún juicio político con Jordan.
- Texto de la minuta y votación: **PENDIENTE**.

### Bloque E — El final: julio de 1893

**E1. Cronología.** Está en la sección 3, con fuentes.
- La reconstruyó un asistente sobre el *Boletín Oficial*, *Intervenciones del Gobierno Federal en las provincias* (1904), la *Colección de leyes y decretos militares* t. 3, *Oratoria argentina* t. IV y *La Prensa*.
- Verifiqué yo la Ley 2947 y el decreto de nombramiento de Olivera en el texto de 1904, pp. 462-464.

**E2. ¿Qué acto produjo el cese del 25/7/1893? HIPÓTESIS FUERTE, con un PROBADO negativo.**
- **PROBADO:** no hay ningún acto nacional sobre Buenos Aires fechado el 25/7/1893.
  - El desarme de Buenos Aires es del 8/7/1893: *Colección…*, t. 3, n.º 2537, pp. 530-531: «Procédase, inmediatamente, al desarme de los mencionados Cuerpos».
  - El acuerdo de desarme del 25/7 es para **Corrientes** (n.º 2547).
  - La Ley 2947 se sancionó el 10/8/1893 y se promulgó el 14/8/1893: «Declárase intervenida la Provincia de Buenos Aires, á efecto de organizar sus Poderes Públicos».
- **PROBADO:** el 25/7/1893 la Cámara sesionó.
  - «Todo el movimiento político ha estado ayer por el lado de la Cámara de Diputados… En las antesalas de la Cámara eran vivamente comentados los decretos del P. E. Nacional, en los que cada diputado veía un avance contra la autonomía provincial».
  - Asistencia según el OCR: «80 diputados en la casa y 39 en el recinto», declarada por el presidente Carbonell. La primera cifra es dudosa. Habló Serantes.
  - Subtítulo: «Excitacion á la representación del Congreso».
  - Fuente: *La Prensa*, 26/7/1893.
  - **Diario de Sesiones** (DS 1893, décima quinta sesión ordinaria del 25/7/1893, pp. 201-213 impresas / PDF pp. 216-228):
    - presidencia de Carbonell; abre «con asistencia de cincuenta y dos señores Diputados»;
    - sumario: «Discusion y aprobacion de un proyecto de declaracion, con motivo del decreto del Poder Ejecutivo Nacional, interviniendo al Banco de la Provincia»;
    - Serantes propone excitar a los representantes en el Congreso a defender la autonomía o renunciar;
    - se vota la declaración de Sáenz y otros. Considera «inconstitucional y atentatorio á los privilegios y derechos de la Provincia de Buenos Aires, el decreto de fecha 20 del corriente interviniendo el Banco de la Provincia», y vería con agrado que los representantes en el Congreso «defendiera[n] la autonomía de este Estado»;
    - resultado: «afirmativa de 32 votos». Se levanta la sesión a las 4 y 40 p. m.
  - **Precisión:** la «minuta contra los decretos del PEN» de la crónica era, concretamente, contra el **decreto del 20/7/1893 que intervino el Banco de la Provincia**.
  - Es la **última sesión del tomo**: el siguiente acta es del 20/4/1894.
- **PROBADO como crónica:** después del 25/7 no hubo sesión válida. El DS lo confirma: no registra ninguna reunión entre el 25/7/1893 y el 20/4/1894.
  - El 9/8 la Legislatura citada no se reunió: «la legislatura ni pensó en reunirse» (*La Prensa*, 10/8/1893).
  - El 16/8 la reunión fue impedida por el ejército (ver E3).
  - El 28/8 los decretos de Olivera declararon «tácitamente la caducidad de los poderes legislativo, ejecutivo y judicial» (*La Prensa*, 29/8/1893).
- **Conclusión, HIPÓTESIS FUERTE:** el registro del Senado fecha el cese en la última sesión regular (25/7/1893) e imputa la causa a la intervención, cuya caducidad formal es de agosto.
- **Texto exacto del acto:** los decretos de Olivera del 28/8/1893 en el *Registro Oficial* de 1893. **PENDIENTE.**

**E3. Última sesión a la que asistió.**
- **25/7/1893: PRESENTE, PROBADO.** Figura en la columna de presentes del Diario de Sesiones, entre «HURTADO» y «JUSTO» (PDF p. 216, p. 201 impresa). No figura entre los ausentes con aviso (Frías, Monsalve, Ortiz de Rozas), los ausentes sin aviso ni los que tenían licencia (Pereyra, Márquez).
  - Su voto en la declaración no consta, porque se votó por signos y sin nombres.
  - Corrige el PENDIENTE anterior, que se debía a que el OCR de *La Prensa* no dejaba leer la lista.
- **16/8/1893, PROBADO como crónica; cotejar el nombre.**
  - Un oficial comunicó a los presidentes del Senado y de Diputados, por orden del interventor transmitida al general Bosch, que «estaba prohibido celebrar sesion».
  - Los diputados se reunieron en el recinto. Sáenz pidió que constara en acta que la Cámara abandonaba el recinto «donde había sido traida por la voluntad del pueblo de la Provincia, cediendo á la intimacion del ejército de línea de la nacion, creado para sostener la Constitucion y las leyes y no para violarlas».
  - Serantes propuso que la Cámara hiciera suya la declaración y se aprobó.
  - Siguen los nombres de «los diputados» presentes, y entre ellos se lee «Julia Jordan» (OCR), con toda probabilidad «Julio Jordan».
  - Fuente: *La Prensa*, 17/8/1893; extracto en `fuentes/la-prensa_ocr/1893-08-17_LaPrensa_legislatura-desalojada.txt`.
  - **Qué prueba:** Julio estuvo en el último acto colectivo de la Cámara, **después** de la fecha oficial de cese.

**E4. Qué hizo durante la revolución. PENDIENTE (cero).**
- Entre el 29/7 y el 25/8/1893 no aparece su nombre en *La Prensa* ni en el *Boletín Oficial*.
- Indicios indirectos:
  - en agosto de 1893 está con la Legislatura del régimen de Costa;
  - el 23/7/1893 un decreto de Costa e Irigoyen encarga al «escribano Jordan» las escrituras de donación de solares (HIPÓTESIS que sea Julio);
  - en diciembre se suma a la Unión Provincial, el partido de los hacendados y de Pellegrini.
- **No hay base para ubicarlo con los radicales ni con los cívicos.**

**E5. Elecciones de 1894.**
- **PROBADO:** el 10/12/1893, en Pilar, en casa de Juan R. Jordan, se instaló el comité local de la Unión Provincial. Fuente: *La Prensa*, 11/12/1893.
  - «delegados ante el comité central: Julio Jordan y Vicente A. Merlo».
  - Presidentes honorarios aclamados: Carlos Pellegrini y Santiago Luro.
  - Para el manifiesto fundacional de la Unión Provincial (Buenos Aires, 14/9/1893), ver *La Prensa*, 15/9/1893.
- Que fuera **candidato en 1894: PENDIENTE (cero en web)**.
- **No integró la Cámara de 1894: PROBADO.** El tomo de 1893 sigue con la Legislatura elegida bajo la intervención («Asamblea de Diputados electos», abril de 1894).
  - Los electos por la 1.ª sección, por decreto del 23/4/1894, son: Matías Mackinlay Zapiola, Joaquín Castellanos, Carlos M. Reyna, Juan M. Videla, Luis Agote, Domingo Fernández, Salvador Curutchet, Martín F. Castilla, José M. Lozano Plomer, Ceferino M. Araujo, Ventura G. Coll, Sebastián Pizarro y Gregorio de Laferrère (PDF p. 255).
  - Entre el 20/4/1894 y el final del tomo no hay **ningún** Jordán diputado. La única aparición de la cadena es una metáfora, «el Jordan que purifique á los partidos políticos» (10/10/1894).
  - No revisé qué otros diputados de 1891-1893 siguieron en 1894.
- **Juan R. Jordan**, comandante militar del Pilar, fue designado por el delegado de la intervención, Carlos Basavilbaso (*La Prensa* 27/8, 24/9 y 9/10/1893); el 4/10/1893 licenció a la guardia nacional. **Es otra persona.** Su parentesco con Julio es un frente nuevo.

### Bloque F — Vida paralela, 1891-1893

- **F1. *La Verdad*.**
  - **PROBADO** que la redacción estaba en Luján. La cabecera facsimilar del n.º 508, año VI, 4/12/1892, en Orzali, *La prensa argentina* (1893), dice: «LUJAN (Bs. As.)… LA VERDAD Director: JULIO JORDAN… DIRECCION Y ADMINISTRACION SAN MARTIN… REDACCION Luján… ORGANO DE LOS INTERESES DE [L]UJAN». Fuente: Google Books [nb1AAQAAMAAJ](https://books.google.com/books?id=nb1AAQAAMAAJ); ficha en IA `laprensaargentin00orzauoft`: fundado el 17/10/1886; redactores Carlos Dollera, Luis R. Perichon y Alfredo J. Verguteur.
  - **El taller de impresión no figura: PENDIENTE.**
  - *La Verdad* no aparece en el *Anuario de la prensa argentina* de 1896 (Navarro Viola) entre los periódicos de Luján. Que hubiera cesado antes de 1896 es HIPÓTESIS.
- **F2. Registro N.º 1 de Luján. PENDIENTE.**
  - No apareció la regencia ni la licencia.
  - La Ley 2444 (art. 11) le imponía remitir copia anual de protocolos.
  - Hay que pedir los protocolos de 1891-1893 en el Archivo General de Tribunales (Departamento Judicial de Mercedes) o en el Colegio de Escribanos y ver quién firma.
- **F3. Domicilio en La Plata. HIPÓTESIS FUERTE para 1892.** El 5/8/1892 dice en el recinto que está «establecido en esta Capital», es decir, en La Plata (DS 1892, pp. 207-213). La dirección sigue PENDIENTE.
  - El 18/5/1891 figura como «Julio Jordan de Lujan» entre los pasajeros llegados a los hoteles «de esta capital» (Hotel de Roma) (*La Prensa*, 19/5/1891): todavía se lo identifica por Luján.
- **F4. Cargos simultáneos.**
  - **PROBADO:** el PE le concedió la escribanía del Banco Hipotecario. *La Prensa*, 17/9/1891: «Al escribano don Julio Jordan le ha sido concedida por el P. E. la escribanía que regenteaba en el Banco Hipotecario el escribano señor Pedro Nolasco Blanco, y de la que hizo renuncia». El contexto de la noticia (visita de Sáenz Peña, Museo de La Plata) sugiere el **Banco Hipotecario de la Provincia**: HIPÓTESIS FUERTE.
  - **PROBADO:** «escribano Julio Jordan» en una resolución de la intervención (López), «La Plata, Noviembre 24 de 1893», sobre cédulas del Banco Hipotecario y el centro agrícola «La Media Luna» (*La Prensa*, 25/11/1893). Identidad: HIPÓTESIS FUERTE.
  - **HIPÓTESIS:** el «escribano Jordan» del decreto de Costa e Irigoyen sobre donación de solares (*La Prensa*, 23/7/1893).
  - Hay un antecedente que la refuerza. El 30/9/1892 el gobierno designó escribanos para las escrituras de tierras fiscales vendidas: «Luis Lacasa, para Villarino; Julio Jordan, Conesa; Ireneo E. Collado, Necochea». Son tres diputados. Fuentes: *El Argentino* 30/9/1892 (IA `BNA_S001184874_18920930N0335`) y Registro Oficial 1892 ([2FMoAQAAMAAJ](https://books.google.com/books?id=2FMoAQAAMAAJ)), según el asistente. HIPÓTESIS FUERTE.
- **Banco Hipotecario, la causa criminal (1893-1894). Frente nuevo y delicado.**
  - *La Prensa*, 3/8/1894: «…[causa seguida] al escribano Julio Jordan, rela[cionada] con los asuntos d[el Banco Hipotecario]».
  - *La Prensa*, 14/8/1894: el juez del crimen dictó sentencia contra el «escribano del Banco Hipotecario Sr. Julio Jordan», por «perforación de cédulas»; «fallo condenando á Julio Jordan á la pena de un año de [ilegible]…». En la misma columna hay «cuatrocientos pesos de multa», pero no está claro que se refiera a él.
  - Verifiqué ambas en el OCR (IA `LaPrensa_BuenosAires_18940803` y `…18940814`). Se conecta con la resolución de la intervención del 24/11/1893 sobre la cancelación de cédulas sin inutilizarlas (Centro Agrícola «La Media Luna»).
  - Identidad con el diputado: **HIPÓTESIS FUERTE**, porque es el mismo cargo concedido en septiembre de 1891.
  - Pena, apelación y resultado final: **PENDIENTE** (expediente; *Acuerdos y Sentencias* de la SCBA).
  - Puede explicar el silencio de 1894 y el traslado posterior al Territorio. No conviene escribirlo en el capítulo hasta ver el expediente.
  - **Vista fiscal (*La Prensa*, 3/7/1894).** El fiscal del crimen Dr. Ortiz dictaminó en la causa de las cancelaciones de doña Rosa Perón de Hartiaos. Lectura de OCR, a cotejar:
    - acusa que «se ha defraudado al Banco Hipotecario, introduciendo vales en lugar de las cédulas en que esas cancelaciones deben efectuarse»;
    - el «procesado Jordan, en su carácter de escribano público, con registro en el Banco», estaba encargado por el art. 17 de la ley orgánica de «hacer las perforaciones ó inutilización de los valores que se entregaban al establecimiento para obtener las cancelaciones»;
    - en los préstamos n.º 33.569 a 33.577 y 33.681 las cédulas «fueron sustituidas por el vale» de fs. 25, pero Jordan dejó constancia de haberse perforado las cédulas en su presencia;
    - de fs. 115 a 128 corren cancelaciones del Banco Constructor de La Plata con la misma falsedad, contra un vale firmado por Eugenio de la Peña;
    - en otros préstamos Jordan omite la fe de perforación y se contenta «con la simple anotacion de cancelado»;
    - en indagatoria reconoció sus firmas, «confesando además no haber presenciado, ni menos inutilizado las cédulas»;
    - su defensa, en un fragmento: que no era práctica del Banco que el escribano hiciera las perforaciones.
  - Extractos en `fuentes/la-prensa_ocr/1894-07-03_…`, `1894-08-03_…`, `1894-08-14_…` y `1894-08-27_…`.
  - **Ojo con la incompatibilidad:** una escribanía de banco oficial por concesión del PE mientras era diputado.
    - **Negativo en el DS 1891 completo:** busqué `Nolasco`, `escribanía del Banco Hipotecario`, `escribano del Banco` e `incompatib`. No hay ningún tratamiento de su nombramiento; solo aparecen debates de presupuesto ajenos a él.
    - Sí está el proyecto del 29/5/1891 de una escribanía anexa al **Banco de la Provincia** (ver C3), que es otro banco.
  - **Frente nuevo, HIPÓTESIS: la denunciante y un colega de bancada.** La vista fiscal nombra a «doña Rosa Perón de Hartiaos». En el DS 1892 hay un diputado **Horacio Harilaos**: lo elige la sección de Calvo, Pita y Davel, jura el 1/5/1892 y está con licencia el 16/12/1892, en la misma lista que Jordan.
    - «Hartiaos» puede ser una mala lectura del OCR por «Harilaos».
    - Si fuera así, la causa de 1894 nacería de cancelaciones de la familia de un compañero de Cámara.
    - **Sin verificar:** hay que ver la imagen de *La Prensa* del 3/7/1894 y buscar el parentesco de Rosa Perón con Horacio Harilaos.
- **F5. Familia. PENDIENTE.** FamilySearch está bloqueado. Bautismos de hijos 1891-1893: buscar en las colecciones 1972912 (parroquias de Buenos Aires: Luján, La Plata) con sesión iniciada.

---

## 3. Cronología 1891-1893

| Fecha | Hecho | Fuente | Estatus |
|---|---|---|---|
| 25/2/1891 | Ley 2399, secciones electorales: Luján en la 1.ª, Pilar en la 2.ª | Leyes PBA, período XXXVII, pp. 205-208 | PROBADO |
| 27/2/1891 | Decreto de convocatoria para el 29/3 | *La Prensa* 28/2/1891 | PROBADO |
| 24/3/1891 | Acuerdo de lista única entre situacionistas y cívicos (33 + 24 diputados) | *La Prensa* 24/3/1891 | PROBADO |
| 25/3/1891 | Julio Jordán en la lista situacionista y en la mixta de la 1.ª sección | *La Prensa* 25/3/1891 | PROBADO |
| 29/3/1891 | Elección; triunfo de la lista mixta; incidentes en Morón | *La Prensa* 29/3 y 31/3/1891 | PROBADO |
| 27-28/4/1891 | Cese de 26 diputados; dictamen de la Comisión de Poderes: Martínez y «Luis Lava…» reemplazan a Chiloteguy y otro; «Julodordas» (Julio Jordan) entre los electos | *La Prensa* 28/4/1891 | PROBADO el dictamen; nombre de Jordán HIPÓTESIS FUERTE (OCR) |
| 28/4/1891 | Incorporación de Julio Jordán | Biblioteca del Senado, mail del 17/12/2026 | PROBADO (fuente institucional) |
| 30/4/1891 | Juramento y elección de autoridades, previstos | *La Prensa* 30/4/1891 | PROBADO (resultado: PENDIENTE) |
| 18/5/1891 | «Julio Jordan de Lujan» en el Hotel de Roma | *La Prensa* 19/5/1891 | PROBADO |
| 22/5/1891 | Integra la Comisión de Reglamento | DS 1891, p. 96 | PROBADO |
| 2/6/1891 | Presenta con Collado el proyecto de requisitos para el título de escribano | DS 1891, pp. 134-135 | PROBADO |
| 30/6/1891 | Entra el despacho de la Comisión 2.ª de Legislación sobre su proyecto: aconseja sancionarlo con modificaciones | DS 1891, p. 238 | PROBADO |
| 7/7/1891 | Votación nominal: vota la minuta Lamela, que da a la Cámara por satisfecha con las explicaciones del ministro de Gobierno (39 a 20) | DS 1891, pp. 291-292 | PROBADO |
| 24/7/1891 | Se lee el despacho sobre el proyecto Collado–Jordán; arts. 6 y 7 suprimidos | DS 1891, pp. 351-352 | PROBADO |
| 4/8/1891 | Moción Niño contra el «diputado Jordan» por la elección municipal de Luján; rechazada. El DS transcribe la exposición de Jacinto Sein (29/7/1891) | *La Prensa* 5/8/1891; DS 1891, pp. 388-396 | PROBADO |
| 25/8/1891 | Discurso de estreno de Jordan, en defensa de los arts. 6 y 7 de su proyecto de escribanos | *La Prensa* 26/8/1891; DS 1891, pp. 457-459 | PROBADO |
| 16/9/1891 c. | El PE le concede la escribanía del Banco Hipotecario | *La Prensa* 17/9/1891 | PROBADO |
| 30/10/1891 | Sanción de la Ley 2444 (título de escribano) | Leyes PBA | PROBADO |
| 30/12/1891 | Firma el pedido de sesiones extraordinarias para prorrogar plazos de la ley del Banco Hipotecario | DS 1891, p. 923 | PROBADO |
| 17/1/1892 | Luján: comisión de vecinos a favor de la candidatura Sáenz Peña, con Julio Jordan | *La Prensa* 18/1/1892 | PROBADO |
| 30/9/1892 | Designado escribano para las tierras fiscales de Conesa (con Lacasa y Collado) | *El Argentino*; Registro Oficial 1892 | HIPÓTESIS FUERTE (según el asistente) |
| 30/1/1892 | Ultimátum de la mayoría provincial al diputado Márquez, firmado por Julio Jordan | *La Prensa* 31/1/1892 | PROBADO |
| 23/3/1892 | Asamblea Legislativa: vota por Roque Sáenz Peña para senador nacional (la cabecera impresa dice 1891, por errata) | DS 1891, PDF p. 995 | PROBADO |
| 24/3/1892 | Respuesta de Roque Sáenz Peña a los diputados, entre ellos Julio Jordan | *La Prensa* 25/3/1892 | PROBADO |
| 28/4/1892 | Vota por Casimiro Villamayor (h.) para presidente de la Cámara | DS 1892, PDF p. 14 | PROBADO |
| 3/5/1892 | Funda un proyecto para cobrar sin multa la Contribución Directa y Patentes; pasa a comisión | DS 1892, pp. 13-15 | PROBADO |
| 10/5/1892 | Integra la Comisión Segunda de Legislación | DS 1892, p. 22 | PROBADO |
| 5/8/1892 | Discurso por la Justicia de Paz rentada: «Yo creo conocer la campaña… alli he nacido» | DS 1892, pp. 207-213 | PROBADO |
| 9/9/1892 | Pide votación nominal sobre el juez de paz rentado; se rechaza | DS 1892, p. 311 | PROBADO |
| 6/10/1892 | *La Verdad* reaparece tras una suspensión (dato previo del proyecto) | *El Tribuno* 6/10/1892 | Del proyecto |
| 2/12/1892 | Licencia para faltar a seis sesiones; su nota pide «un mes» por tener que ausentarse de la capital | DS 1892, PDF p. 478 | PROBADO |
| 1/11/1892 | «Telegrama de Adulación» a Costa (dato previo) | *El Tribuno* 1/11/1892 | Del proyecto (HIPÓTESIS FUERTE) |
| 1/5/1893 | Presente en la Asamblea de apertura del período XL | DS Senado 1893 | PROBADO (según el asistente) |
| 28/4/1893 | Votación nominal de presidente provisorio: vota por Romero y, en el desempate, por Carbonell (pierde 20 a 10 con Villamayor). Mesa: Llanos, Carbonell, Quiroga | DS 1893, pp. 14-15 | PROBADO |
| 5/5/1893 | Vocal de la comisión Primera de Hacienda (nómina leída ese día; con cargos el 19/5) | DS 1893, p. 21 | PROBADO |
| 16/5/1893 | Propone ponerse de pie, sin levantar la sesión, por la muerte del senador Ramos Mejía | DS 1893, PDF p. 33 | PROBADO |
| 19/5/1893 | Funda el proyecto de 10.000 pesos para el hospital de las Hermanas de los Pobres de Luján; pasa a Primera de Hacienda | DS 1893, pp. 31-32 | PROBADO |
| 20/6/1893 | Pide que conste su voto en contra de discutir por capítulos la ley de Justicia de Paz | DS 1893, p. 87 | PROBADO (alcance: HIPÓTESIS FUERTE) |
| 23/6/1893 | Permiso para retirarse de la sesión por «motivos privados, poderosos» (no es una licencia larga) | DS 1893, pp. 105-107 | PROBADO |
| 14/7/1893 | Funda el proyecto sobre contadores públicos | DS 1893, pp. 179-180 | PROBADO |
| 29/5/1893 | Última ley sancionada antes de la caída (2495) | Leyes PBA | PROBADO |
| 8/7/1893 | Decreto nacional de desarme de las fuerzas de Buenos Aires | *Colección leyes y decretos militares* t. 3, n.º 2537 | PROBADO |
| 23/7/1893 | Decreto de Costa e Irigoyen: «El escribano Jordan dará cuenta…» de las escrituras de solares donados | *La Prensa* 23/7/1893 | PROBADO el texto; identidad HIPÓTESIS |
| 24/7/1893 | El Senado provincial no se reúne por obstrucción | *La Prensa* 25/7/1893 | PROBADO (crónica) |
| **25/7/1893** | **Última sesión regular de Diputados**: declaración contra el decreto nacional del 20/7 que intervino el Banco de la Provincia (32 votos); renuncia de Irigoyen a Hacienda. **Jordan, presente** | *La Prensa* 26/7/1893; DS 1893, pp. 201-213 | PROBADO |
| 29-30/7/1893 | Estalla la revolución radical en la provincia | Telegrama de Costa del 30/7 (*Oratoria argentina* IV, según el asistente; página a verificar) | PROBADO (hecho público) |
| 5/8/1893 | Renuncia de Costa ante la Asamblea General | *Oratoria argentina* IV (según el asistente; página a verificar) | PROBADO (hecho público) |
| 7/8/1893 | Juan Carlos Belgrano, gobernador provisorio radical | *La Prensa* 8/8/1893 | PROBADO |
| 9/8/1893 | La Legislatura citada no se reúne | *La Prensa* 10/8/1893 | PROBADO (crónica) |
| 10/8/1893 | El Congreso sanciona la intervención (Ley 2947): 50 a 5 en Diputados, unanimidad en el Senado | *Boletín Oficial* 11/8/1893; Debenedetti 1972 (cita el DS de la Nación de 1893, p. 390) | PROBADO |
| 14/8/1893 | Promulgación de la Ley 2947; Eduardo Olivera, interventor | *Intervenciones…* (1904) t. I, pp. 462-464 | PROBADO (verificado) |
| 16/8/1893 | Se prohíbe sesionar; los diputados protestan y dejan el recinto; «J[uli]o Jordan» presente | *La Prensa* 17/8/1893 | PROBADO (cotejar nombre) |
| 18/8/1893 | Olivera asume en La Plata | *La Prensa* 19/8/1893; Debenedetti 1972 | PROBADO |
| 28/8/1893 | Decretos de Olivera: caducidad tácita de los poderes provinciales | *La Prensa* 29/8/1893 | PROBADO (crónica; texto PENDIENTE) |
| 14/9/1893 | Manifiesto de la Unión Provincial | *La Prensa* 15/9/1893 | PROBADO |
| 20/9/1893 | Lucio V. López reemplaza a Olivera como interventor | *Intervenciones…* (1904) t. I (según el asistente; página a verificar) | PROBADO (hecho público) |
| 24/11/1893 | Resolución de López que menciona al «escribano Julio Jordan» (Banco Hipotecario) | *La Prensa* 25/11/1893 | PROBADO el texto |
| 10/12/1893 | Pilar: comité local de la Unión Provincial; delegados Julio Jordan y Vicente A. Merlo | *La Prensa* 11/12/1893 | PROBADO |
| 3/8 y 14/8/1894 | Causa y fallo contra el «escribano del Banco Hipotecario Sr. Julio Jordan» (perforación de cédulas) | *La Prensa* 3/8 y 14/8/1894 | PROBADO el texto; identidad HIPÓTESIS FUERTE |
| 23/4/1894 | Decreto que aprueba la elección de la 1.ª sección: Jordan no está entre los 13 electos | DS 1893 (Legislatura de 1894), PDF p. 255 | PROBADO |
| 23/5/1894 | Fin de la intervención | Asistente, sobre *Intervenciones…* (1904) y el *Boletín Oficial* del 24/5/1894 | HIPÓTESIS FUERTE (fecha a verificar) |

---

## 4. Tabla de leyes del período (2403 a 2495)

- **Sanción:** fecha del pie de cada ley, leída por OCR del escaneo de normas.gba.gob.ar; si quedó ilegible, ver el PDF.
- **Promulgación y materia:** de la ficha de normas.gba.
- **Firma por Diputados:** apellido que firma por la Cámara, sin indicar cargo.
- **Papel de Julio:** sin el Diario de Sesiones solo se puede marcar la 2444; en el resto, «No consta».

| Ley | Sanción (pie de la ley, OCR) | Promulgación | Materia (resumen oficial) | Firma por Diputados | Papel de Julio |
|---|---|---|---|---|---|
| [2403](https://normas.gba.gob.ar/ar-b/ley/1891/2403/14045) | 15/05/1891 | 16/05/1891 | Incorporando la partida recaudacion del puerto al presupuesto. | Benjamín C. González | No consta |
| [2404](https://normas.gba.gob.ar/ar-b/ley/1891/2404/14061) | 19/05/1891 | 30/05/1891 | Declarando que los miembros del poder legislativo y demas funcionarios que desempeñen un cargo que no dure mas de tres años, no se encuentran comprendidos en los beneficios de la ley 1511 -entrega de casas para los empleados publicos en la nueva capital. | Eduardo Sáenz | Lo alcanza en lo personal: excluye de los beneficios de «la ley de 12 de agosto de 1882» (n.º 1511) a los cargos de no más de tres años, como el suyo. La compilación titula «jubilación» y normas.gba resume «entrega de casas»: discrepancia a resolver. Voto: PENDIENTE. |
| [2405](https://normas.gba.gob.ar/ar-b/ley/1891/2405/14077) | ilegible en OCR | 08/06/1891 | Dieta correspondiente al aumento de la representación legislativa. | Eduardo Sáenz | No consta |
| [2406](https://normas.gba.gob.ar/ar-b/ley/1891/2406/14093) | 16/06/1891 | 17/06/1891 | Servicio de anualidades vencidas del banco hipotecario. | Eduardo Sáenz | No consta |
| [2407](https://normas.gba.gob.ar/ar-b/ley/1891/2407/14110) | 11/06/1891 | 18/06/1891 | Venta de un terreno escolar en mercedes y construccion de un edificio para escuela rural. | Eduardo Sáenz | No consta |
| [2408](https://normas.gba.gob.ar/ar-b/ley/1891/2408/14126) | 23/06/1891 | 25/06/1891 | Plazo para pago de impuesto. | Eduardo Sáenz | No consta |
| [2409](https://normas.gba.gob.ar/ar-b/ley/1891/2409/14143) | 06/07/1891 | 08/07/1891 | Licencia a las pensionistas dolores y esther de la vega para residir en buenos aires. | Eduardo Sáenz | No consta |
| [2410](https://normas.gba.gob.ar/ar-b/ley/1891/2410/14160) | ilegible en OCR | 08/07/1891 | Licencia al jubilado pedro lacabanne para residir en buenos aires. | ilegible en OCR | No consta |
| [2411](https://normas.gba.gob.ar/ar-b/ley/1891/2411/14176) | ilegible en OCR | 08/07/1891 | Derogacion de la ley 1666 sobre empedrado en los municipios. | ilegible en OCR | No consta |
| [2412](https://normas.gba.gob.ar/ar-b/ley/1891/2412/14193) | ilegible en OCR | 10/07/1891 | Supresion de partidas del presupuesto de 1891. | ilegible en OCR | No consta |
| [2413](https://normas.gba.gob.ar/ar-b/ley/1891/2413/14209) | 14/07/1891 | 14/07/1891 | Servicio de cedulas del banco hipotecario. | Eduardo Sáenz | No consta |
| [2414](https://normas.gba.gob.ar/ar-b/ley/1891/2414/14226) | 29/05/1891 | 29/05/1891 | Derogacion de los articulos 163 y 168 de la ley 2337 sobre contabilidad. | Eduardo Sáenz | No consta |
| [2415](https://normas.gba.gob.ar/ar-b/ley/1891/2415/14242) | 31/07/1891 | 01/08/1891 | Restablecimiento de las costas de actuacion. | Eduardo Sáenz | No consta |
| [2416](https://normas.gba.gob.ar/ar-b/ley/1891/2416/14259) | 31/07/1891 | 01/08/1891 | Creacion del partido de general belgrano. | Eduardo Sáenz | No consta |
| [2417](https://normas.gba.gob.ar/ar-b/ley/1891/2417/14276) | 03/08/1891 | 04/08/1891 | Tarifa portuaria de la plata para 1891. | Eduardo Sáenz | No consta |
| [2418](https://normas.gba.gob.ar/ar-b/ley/1891/2418/14292) | 20/08/1891 | 22/08/1891 | Plazo para pago de contribucion directa y patentes. | Eduardo Sáenz | No consta |
| [2419](https://normas.gba.gob.ar/ar-b/ley/1891/2419/14308) | 28/08/1891 | 01/09/1891 | Prorroga de sesiones legislativas periodo xxxviii. | Eduardo Sáenz | No consta |
| [2420](https://normas.gba.gob.ar/ar-b/ley/1891/2420/14324) | ilegible en OCR | 01/09/1891 | Subsidio a la sociedad de beneficencia de la plata. | Eduardo Sáenz | No consta |
| [2421](https://normas.gba.gob.ar/ar-b/ley/1891/2421/14342) | 04/09/1891 | 10/09/1891 | Creacion del partido de saavedra. | Eduardo Sáenz | No consta |
| [2422](https://normas.gba.gob.ar/ar-b/ley/1891/2422/14359) | 04/09/1891 | 12/09/1891 | Subsidio a la viuda e hijos de guillermo ball. | Eduardo Sáenz | No consta |
| [2423](https://normas.gba.gob.ar/ar-b/ley/1891/2423/14376) | 10/09/1891 | 15/09/1891 | Fija los límites del partido de florencio varela. | Benjamín C. González | No consta |
| [2424](https://normas.gba.gob.ar/ar-b/ley/1891/2424/14393) | 10/09/1891 | — | Subvencion al instituto de sordomudos de la plata. | Benjamín C. González | No consta |
| [2425](https://normas.gba.gob.ar/ar-b/ley/1891/2425/14410) | 17/09/1891 | 18/09/1891 | Modificacion del articulo 16 de la ley 2378 sobre registro de la propiedad. | Benjamín C. González | Materia de su oficio (Registro de la Propiedad). Voto: PENDIENTE. |
| [2426](https://normas.gba.gob.ar/ar-b/ley/1891/2426/14428) | 19/09/1891 | 19/09/1891 | Reapertura del padron electoral. | Benjamín C. González | No consta |
| [2427](https://normas.gba.gob.ar/ar-b/ley/1891/2427/14447) | ilegible en OCR | 29/09/1891 | Denominacion de general paz al partido de ranchos. | ilegible en OCR | No consta |
| [2428](https://normas.gba.gob.ar/ar-b/ley/1891/2428/14465) | ilegible en OCR | 29/09/1891 | Creacion del partido de general alvarado. | ilegible en OCR | No consta |
| [2429](https://normas.gba.gob.ar/ar-b/ley/1891/2429/14483) | 05/11/1891 | 06/10/1891 | Formacion del padron de extranjeros. | Eduardo Sáenz | No consta |
| [2430](https://normas.gba.gob.ar/ar-b/ley/1891/2430/14504) | 05/11/1891 | 06/10/1891 | Restablecimiento de la feria judicial. | Eduardo Sáenz | No consta |
| [2431](https://normas.gba.gob.ar/ar-b/ley/1891/2431/14521) | ilegible en OCR | 06/10/1891 | Prorrogando el plazo establecido por el articulo 11 de la ley 2413 sobre pago de interes punitorio al banco hipotecario. | ilegible en OCR | No consta |
| [2432](https://normas.gba.gob.ar/ar-b/ley/1891/2432/14539) | ilegible en OCR | 06/10/1891 | Licencia a la pensionista faustina sarmiento de belin para residir en buenos aires. | Eduardo Sáenz | No consta |
| [2433](https://normas.gba.gob.ar/ar-b/ley/1891/2433/14557) | 05/11/1891 | 08/10/1891 | Plazo para pago de contribucion directa. | Eduardo Sáenz | No consta |
| [2434](https://normas.gba.gob.ar/ar-b/ley/1891/2434/14576) | ilegible en OCR | 08/10/1891 | Plazo para inscripcion de titulos de propiedad. | Eduardo Sáenz | No consta |
| [2435](https://normas.gba.gob.ar/ar-b/ley/1891/2435/14593) | ilegible en OCR | 17/10/1891 | Aceptacion de las bases de la ley nacional 2789 y nuevo regimen del banco de la provincia. | ilegible en OCR | No consta |
| [2436](https://normas.gba.gob.ar/ar-b/ley/1891/2436/14611) | 12/11/1891 | 17/10/1891 | Licencia a la jubilada carmen arneaud para residir fuera de la provincia. | Eduardo Sáenz | No consta |
| [2437](https://normas.gba.gob.ar/ar-b/ley/1891/2437/14629) | 19/11/1891 | 22/10/1891 | Creacion del partido de general pinto y denominando general lavalle al partido de ajo. | Eduardo Sáenz | No consta |
| [2438](https://normas.gba.gob.ar/ar-b/ley/1891/2438/14647) | 19/11/1891 | 23/10/1891 | Aumento de presupuesto para estudios y amojonamiento de caminos. | Eduardo Sáenz | No consta |
| [2439](https://normas.gba.gob.ar/ar-b/ley/1891/2439/14665) | ilegible en OCR | 26/10/1891 | Se autoriza la venta de un terreno escolar en maipu y un edificio perteneciente al consejo escolar. | ilegible en OCR | No consta |
| [2440](https://normas.gba.gob.ar/ar-b/ley/1891/2440/14683) | 26/11/1891 | 28/10/1891 | Admision de cedulas para cancelacion de hipotecas. | Eduardo Sáenz | No consta |
| [2441](https://normas.gba.gob.ar/ar-b/ley/1891/2441/14703) | 26/11/1891 | 28/10/1891 | Licencia al jubilado manuel escobar para residir fuera de la capital. | Eduardo Sáenz | No consta |
| [2442](https://normas.gba.gob.ar/ar-b/ley/1891/2442/14721) | 29/11/1891 | 31/10/1891 | Gastos para combatir la invasion de langosta. | Eduardo Sáenz | No consta |
| [2443](https://normas.gba.gob.ar/ar-b/ley/1891/2443/14739) | ilegible en OCR | 31/10/1891 | Suspension de sueldos y partidas del presupuesto de 1891. | ilegible en OCR | No consta |
| [2444](https://normas.gba.gob.ar/ar-b/ley/1891/2444/14756) | 30/11/1891 | 17/11/1891 | Requisitos para optar al titulo de escribano publico. | Eduardo Sáenz | Intervino en el debate en Diputados (crónica de *La Prensa*, 26/8/1891): defendió artículos del proyecto originario. HIPÓTESIS FUERTE de que es el mismo proyecto. |
| [2445](https://normas.gba.gob.ar/ar-b/ley/1891/2445/14772) | ilegible en OCR | 04/11/1891 | Cesion de chacras baldias a la municipalidad de lincoln. | ilegible en OCR | No consta |
| [2446](https://normas.gba.gob.ar/ar-b/ley/1891/2446/14788) | 04/12/1891 | 06/11/1891 | Remuneracion al personal del registro de la propiedad y derogacion del articulo 28 de la ley 2378 sobre creacion de oficinas del mismo. | Eduardo Sáenz | Materia de su oficio (Registro de la Propiedad). Voto: PENDIENTE. |
| [2447](https://normas.gba.gob.ar/ar-b/ley/1891/2447/14804) | 30/11/1891 | 06/11/1891 | Licencia al jubilado mariano ruiz huidobro para residir fuera de la capital. | Eduardo Sáenz | No consta |
| [2448](https://normas.gba.gob.ar/ar-b/ley/1891/2448/14820) | [OCR: doce de novjenire] | 20/11/1891 | Patentes para 1892 | Benjamín C. González | No consta |
| [2449](https://normas.gba.gob.ar/ar-b/ley/1891/2449/14837) | 12/12/1891 | 20/11/1891 | Derecho de puerto y muelles de la plata para 1892. | Benjamín C. González | No consta |
| [2450](https://normas.gba.gob.ar/ar-b/ley/1891/2450/14853) | 30/13/1891 | 31/12/1891 | Papel sellado para 1892. | Eduardo Sáenz | No consta |
| [2451](https://normas.gba.gob.ar/ar-b/ley/1892/2451/14869) | 03/02/1892 | 05/02/1892 | Impuesto sobre la renta de titulos. | Eduardo Sáenz | No consta |
| [2452](https://normas.gba.gob.ar/ar-b/ley/1892/2452/14885) | ilegible en OCR | 05/02/1892 | Refuerzo de partidas, presupuesto de 1891. | ilegible en OCR | No consta |
| [2453](https://normas.gba.gob.ar/ar-b/ley/1892/2453/14902) | 03/02/1892 | 06/02/1892 | Contribucion directa para 1892. | Eduardo Sáenz | No consta |
| [2454](https://normas.gba.gob.ar/ar-b/ley/1892/2454/14919) | ilegible en OCR | 08/02/1892 | Presupuesto general para 1892. | ilegible en OCR | No consta |
| [2455](https://normas.gba.gob.ar/ar-b/ley/1892/2455/14935) | ilegible en OCR | 08/02/1892 | Presupuesto legislativo para 1892. | ilegible en OCR | No consta |
| [2456](https://normas.gba.gob.ar/ar-b/ley/1892/2456/14951) | ilegible en OCR | 08/02/1892 | Presupuesto escolar para 1892. | ilegible en OCR | No consta |
| [2457](https://normas.gba.gob.ar/ar-b/ley/1892/2457/14967) | 09/06/1892 | 14/06/1892 | Supresion de partidas del presupuesto de 1892. | Casimiro Villamayor (h.) | No consta |
| [2458](https://normas.gba.gob.ar/ar-b/ley/1892/2458/14984) | 09/06/1892 | 14/06/1892 | Supresion de partidas del presupuesto de 1892. | Casimiro Villamayor (h.) | No consta |
| [2459](https://normas.gba.gob.ar/ar-b/ley/1892/2459/15000) | ilegible en OCR | 02/07/1892 | Creditos suplementarios, presupuesto legislativo de 1892. | Julio Llanos | No consta |
| [2460](https://normas.gba.gob.ar/ar-b/ley/1892/2460/15016) | ilegible en OCR | 15/07/1892 | Creacion del partido de pehuajo y fundacion de la colonia del mismo nombre. | ilegible en OCR | No consta |
| [2461](https://normas.gba.gob.ar/ar-b/ley/1892/2461/15032) | ilegible en OCR | 05/08/1892 | Donacion de tierras a la sociedad de beneficencia de la plata. | ilegible en OCR | No consta |
| [2462](https://normas.gba.gob.ar/ar-b/ley/1892/2462/15048) | ilegible en OCR | 05/08/1892 | Supresion del fiscal de camaras y creacion de juzgados y puestos en el departamento de la capital. | ilegible en OCR | No consta |
| [2463](https://normas.gba.gob.ar/ar-b/ley/1892/2463/15065) | 30/05/1892 | 11/08/1892 | Aumento de subvencion a la sociedad de beneficencia de la plata (presupuesto de 1892). | Nicasio V. Carbonell | No consta |
| [2464](https://normas.gba.gob.ar/ar-b/ley/1892/2464/15081) | ilegible en OCR | 12/08/1892 | Contribucion mensual para creacion y sostenimiento de la escuela normal de la provincia. becas. | ilegible en OCR | No consta |
| [2465](https://normas.gba.gob.ar/ar-b/ley/1892/2465/15098) | ilegible en OCR | 17/08/1892 | Licencia al jubilado tomas isla para residir en la capital federal. | ilegible en OCR | No consta |
| [2466](https://normas.gba.gob.ar/ar-b/ley/1892/2466/15114) | ilegible en OCR | 23/08/1892 | Contribucion para construccion de un puente sobre el rio colorado. | ilegible en OCR | No consta |
| [2467](https://normas.gba.gob.ar/ar-b/ley/1892/2467/15130) | [OCR: diecinueye de agosto] | 23/08/1892 | Prorroga de sesiones legislativas periodo xxxix. | Casimiro Villamayor (h.) | No consta |
| [2468](https://normas.gba.gob.ar/ar-b/ley/1892/2468/15146) | 20/08/1892 | 27/08/1892 | Derechos de entrada y estadia por exportacion de hacienda por el puerto de la plata. | Casimiro Villamayor (h.) | No consta |
| [2469](https://normas.gba.gob.ar/ar-b/ley/1892/2469/15163) | ilegible en OCR | 06/09/1892 | Reapertura del padron para 1892. | ilegible en OCR | No consta |
| [2470](https://normas.gba.gob.ar/ar-b/ley/1892/2470/15179) | ilegible en OCR | 15/09/1892 | Establecimientos para escuelas practicas de agricultura y ganaderia. | ilegible en OCR | No consta |
| [2471](https://normas.gba.gob.ar/ar-b/ley/1892/2471/15195) | 22/09/1892 | 18/10/1892 | Subvencion al hospital de san nicolas. | Casimiro Villamayor (h.) | No consta |
| [2472](https://normas.gba.gob.ar/ar-b/ley/1892/2472/15211) | 25/11/1892 | 27/10/1892 | Rescision del contrato con jorge gianolla sobre ferrocarril de saladillo a sierras bayas. | Casimiro Villamayor (h.) | No consta |
| [2473](https://normas.gba.gob.ar/ar-b/ley/1892/2473/15227) | ilegible en OCR | 28/10/1892 | Derogacion del articulo 60 de la ley 2450 sobre papel sellado y articulo 18 de la ley 2454 de presupuesto. | ilegible en OCR | No consta |
| [2474](https://normas.gba.gob.ar/ar-b/ley/1892/2474/15243) | 27/11/1892 | 31/10/1892 | Creacion del partido de colon. | Casimiro Villamayor (h.) | No consta |
| [2475](https://normas.gba.gob.ar/ar-b/ley/1892/2475/15260) | 27/11/1892 | 31/10/1892 | Licencia al jubilado clemente b. mendizabal para residir en la capital federal. | Casimiro Villamayor (h.) | No consta |
| [2476](https://normas.gba.gob.ar/ar-b/ley/1892/2476/15277) | ilegible en OCR | 31/10/1892 | Licencia al jubilado juan sustaita para residir fuera de la provincia. | Casimiro Villamayor (h.) | No consta |
| [2477](https://normas.gba.gob.ar/ar-b/ley/1892/2477/15294) | 27/11/1892 | 31/10/1892 | Licencia a la jubilada carolina lavalle de del campo para residir fuera de la provincia. | Casimiro Villamayor (h.) | No consta |
| [2478](https://normas.gba.gob.ar/ar-b/ley/1892/2478/15311) | ilegible en OCR | 04/11/1892 | Licencia a la pensionista cecilia fernandez para residir fuera de la provincia. | ilegible en OCR | No consta |
| [2479](https://normas.gba.gob.ar/ar-b/ley/1892/2479/15329) | ilegible en OCR | 03/11/1892 | Plazo para inscripcion de titulos de propiedad. | Casimiro Villamayor (h.) | No consta |
| [2480](https://normas.gba.gob.ar/ar-b/ley/1892/2480/15346) | [OCR: veintian de novismbre] | 23/11/1892 | Credito suplementario de 1172500 pesos, presupuesto de 1892, para reforzar partidas. | Casimiro Villamayor (h.) | No consta |
| [2481](https://normas.gba.gob.ar/ar-b/ley/1892/2481/15363) | 05/13/1892 | 06/12/1892 | Obligacion de extinguir la langosta. | Casimiro Villamayor (h.) | No consta |
| [2482](https://normas.gba.gob.ar/ar-b/ley/1892/2482/15380) | 20/13/1892 | 22/12/1892 | Pago de personal y gastos autorizados por la ley 2462, sobre juzgados de la capital. | Julio Llanos | No consta |
| [2483](https://normas.gba.gob.ar/ar-b/ley/1892/2483/15396) | 20/13/1892 | 22/12/1892 | Venta de tierras a justo p. hernandez en olavarria. | Julio Llanos | No consta |
| [2484](https://normas.gba.gob.ar/ar-b/ley/1892/2484/15412) | ilegible en OCR | 29/12/1892 | Presupuesto e impuestos para 1893. | ilegible en OCR | No consta |
| [2485](https://normas.gba.gob.ar/ar-b/ley/1893/2485/15428) | ilegible en OCR | 04/01/1893 | Credito suplementario de 12.000 pesos, al presupuesto legislativo de 1892 para pagos de publicaciones de sesiones. | Casimiro Villamayor (h.) | No consta |
| [2486](https://normas.gba.gob.ar/ar-b/ley/1893/2486/15445) | ilegible en OCR | 17/01/1893 | (ley 2722 deroga disposiciones de la presente con excepciones) obras de desagüe en el sud de la provincia. | ilegible en OCR | No consta |
| [2487](https://normas.gba.gob.ar/ar-b/ley/1893/2487/15462) | ilegible en OCR | 19/01/1893 | Presupuesto legislativo para 1893. | ilegible en OCR | No consta |
| [2488](https://normas.gba.gob.ar/ar-b/ley/1893/2488/15479) | ilegible en OCR | 24/01/1893 | Aprobacion del decreto restableciendo el funcionamiento de los talleres de la imprenta del museo. | Casimiro Villamayor (h.) | No consta |
| [2489](https://normas.gba.gob.ar/ar-b/ley/1893/2489/15496) | [OCR: treinta y un de ener] | 03/02/1893 | Credito suplementario de 99.690,70 pesos, para pago de deudas al ferrocarril sud. | Julio Llanos | No consta |
| [2490](https://normas.gba.gob.ar/ar-b/ley/1893/2490/15512) | ilegible en OCR | 03/02/1893 | Pago en bonos o cupones de los servicios adeudados al banco hipotecario, hasta el 14 de julio de 1891. cancelacion de su deuda con el banco de la provincia. arreglos con los deudores, etc. | ilegible en OCR | No consta |
| [2491](https://normas.gba.gob.ar/ar-b/ley/1893/2491/15528) | 31/01/1893 | 03/02/1893 | Organizacion de la oficina de asuntos legales del banco de la provincia. | Julio Llanos | No consta |
| [2492](https://normas.gba.gob.ar/ar-b/ley/1893/2492/15545) | 09/02/1893 | 16/02/1893 | Presupuesto de la escuela normal. | Julio Llanos | No consta |
| [2493](https://normas.gba.gob.ar/ar-b/ley/1893/2493/15561) | ilegible en OCR | 01/03/1893 | Aumento de sueldo a los docentes de la provincia. | ilegible en OCR | No consta |
| [2494](https://normas.gba.gob.ar/ar-b/ley/1893/2494/15578) | 27/02/1893 | 01/03/1893 | Personal y gastos autorizados por ley 2378, sobre registro de la propiedad. | Julio Llanos | Materia de su oficio (Registro de la Propiedad). Voto: PENDIENTE. |
| [2495](https://normas.gba.gob.ar/ar-b/ley/1893/2495/15595) | 29/05/1893 | 31/05/1893 | Aumento de subvencion a la sociedad de beneficencia de la plata. (presupuesto de 1893). | Eduardo Sáenz | No consta |

---

## 5. Tabla de comisiones integradas

| Comisión | Fecha de designación | Compañeros | Fuente | Estatus |
|---|---|---|---|---|
| Primera de Hacienda (vocal) | 5/5/1893 (con cargos, 19/5/1893) | Alejandro Calvo (presidente), Domingo De María (secretario), Sebastián Pizarro, Tomás B. Pita | DS 1893, [51E7AQAAMAAJ](https://books.google.com/books?id=51E7AQAAMAAJ) | PROBADO |
| Reglamento | 22/5/1891 | Delfor del Valle, Máximo Portela, Eduardo Arana, Ireneo Collado | DS 1891, p. 96 impresa (PDF p. 103) | PROBADO |
| Segunda de Legislación | 10/5/1892 | Eduardo Sáenz, Horacio Calderón, Agustín Battilana, Leopoldo R. Casal | DS 1892, p. 22 impresa (PDF p. 29) | PROBADO |

- **Confirmado:** en 1891 Jordan **no** integraba la Comisión 2.ª de Legislación, que firmaron Muzlera, Calderón, Ugalde y Basavilbaso. Por eso defendió su proyecto **contra** el despacho.
- En 1892 entró a esa misma comisión. En 1893 pasó a la Primera de Hacienda.
- El tomo de 1893 completo confirma que no integró ninguna otra comisión en 1893.

---

## 6. Correcciones a lo ya escrito del Capítulo IV

Sin acceso a los borradores, las formulo contra lo que trae el encargo.

1. **CORRECCIÓN — Pilar no era parte de la 1.ª sección en 1891.**
   - Por la Ley 2399, Pilar estaba en la 2.ª. Julio fue electo por la 1.ª, la de Luján.
   - Toda frase que diga que representó a Pilar, o que la 1.ª sección incluía Pilar, hay que corregirla.
   - La delegación del Pilar ante la Unión Provincial (diciembre de 1893) es otra cosa y sigue en pie.
2. **CORRECCIÓN — El cese del 25/7/1893 no fue por un acto de intervención de ese día.**
   - Ese día no hubo intervención: la Cámara sesionó y sancionó una minuta contra el gobierno nacional.
   - La intervención es la Ley 2947 (10/14 de agosto) y la caducidad, los decretos de Olivera (28/8).
   - Redacción sugerida: «su mandato terminó de hecho con la última sesión del 25 de julio de 1893, y de derecho con la caducidad de los poderes provinciales que trajo la intervención nacional».
3. **AGREGADO que matiza el cese — Julio estuvo en la Cámara el 16/8/1893.** Si el capítulo dice que dejó la banca el 25 de julio, hay que agregar que tres semanas después estuvo entre los diputados que dejaron el recinto bajo la intimación del ejército.
4. **CORRECCIÓN — La hipótesis «período = año − 1872» es falsa.** 1891 es el período XXXVIII, 1892 el XXXIX y 1893 el XL.
5. **PRECISIÓN — Presidentes de la Cámara.** No conviene copiar la lista de Wikipedia sin matices (ver C1). Sáenz firma también en mayo de 1893 y la sesión del 25/7/1893 la presidió Carbonell.
6. **PRECISIÓN — Filiación política en 1891-1893.** Julio entra como candidato **situacionista** (Partido Provincial de Costa) dentro de la lista mixta, firma con la mayoría provincial en 1892 y termina en la **Unión Provincial** en diciembre de 1893. Esto refuerza el «Telegrama de Adulación» del 1/11/1892 como de Julio I.
7. **AGREGADO — Escribano del Banco Hipotecario desde septiembre de 1891.** Cargo nuevo, que no estaba en el perfil.
8. **ADVERTENCIA — El artículo de Barba y Mamblona sobre la «anulación de las elecciones del 29 de marzo»** (*Anuario IHA* 1, 2000) se refiere a **1908**, no a 1891. No usarlo.
9. **CORRECCIÓN DE FUENTE — Los Diarios de Sesiones sí están digitalizados** (Google Books, 1891-1893), aunque la DIL dijo lo contrario. Conviene avisarle con cortesía y citar los tomos por su signatura de Google Books, además del impreso.
10. **AGREGADO — Actuación parlamentaria concreta:** proyecto Collado–Jordán (origen probable de la Ley 2444), Primera de Hacienda en 1893, Hermanas de los Pobres de Luján, contadores públicos y licencias. El capítulo puede dejar de decir que no hay rastro de su labor en la Cámara.
11. **AGREGADO (fuera de período), según el asistente:** el Consejo Escolar de Luján está documentado también en 1890 (*El Monitor de la Educación Común*), no solo en 1889. El fin del mandato municipal en noviembre de 1888 queda confirmado (*La Nación*, 27/11/1888).
12. **ALERTA — Condena de 1894.** No está en el capítulo. Antes de escribir nada hay que ver el expediente (ver F4).
13. **ALERTA — Homónimo para el hijo.** En el Registro Oficial de 1927 hay un «Julio M. Jordan, matrícula 35, clase 1891», en Avellaneda ([41coAQAAMAAJ](https://books.google.com/books?id=41coAQAAMAAJ), según el asistente). La clase 1891 no coincide con el nacimiento c. 1888 que el proyecto asigna al hijo: o es otro, o el dato del hijo hay que revisarlo.
14. **CORRECCIÓN PROPIA — Fechas del proyecto Collado–Jordán.**
    - Este informe decía: «Despacho fechado en La Plata el 20/6/1891 y tratado en la sesión del 24/7/1891, p. 351».
    - Con el tomo completo, la secuencia es:
      - presentado el **2/6/1891** (pp. 134-135);
      - el despacho entra el **30/6/1891** (p. 238);
      - se lee y se considera el **24/7/1891** (pp. 351-352; la p. 351 del asistente es correcta);
      - debate en particular, con el discurso de Jordan, el **25/8/1891**.
    - La fecha del despacho, 20/6 o 30/6, queda a cotejar con la imagen.
15. **CORRECCIÓN PROPIA — «No parece que integrara esa comisión»** (sección 5). Era cierto para 1891, pero en **1892 integró la Segunda de Legislación**. Sus comisiones fueron Reglamento (1891), Segunda de Legislación (1892) y Primera de Hacienda (1893).
16. **CORRECCIÓN DE FECHA DE FUENTE — Asamblea del «23 de marzo de 1891».** La cabecera del DS dice 1891, pero es una errata: la sesión es del 23/3/1892 (razones en C5). Anoto la excepción a la regla 4 de forma explícita.
17. **PRECISIÓN — Roque, no Luis.** En la Asamblea del 23/3/1892 Jordan votó por **Roque** Sáenz Peña. Si el capítulo vincula a Julio con la candidatura de Luis Sáenz Peña en 1892, hay que revisarlo. La junta de Luján de enero de 1892 queda como HIPÓTESIS FUERTE de que era por Roque.
18. **PRECISIÓN — Autor de la exposición de Luján.** *La Prensa* habla del «presidente de la municipalidad». El DS da el nombre y el cargo: **Jacinto Sein, presidente del Concejo Deliberante**. El texto tiene fecha del 29/7/1891 y va dirigido al comisario Hermenegildo Montoya.
19. **AGREGADO — Discurso de estreno con fecha:** 25/8/1891. Antes figuraba como «fecha PENDIENTE».
20. **AGREGADO — Votaciones nominales:**
    - con el oficialismo en la minuta Lamela (7/7/1891);
    - por Villamayor para presidente de la Cámara (28/4/1892);
    - por Roque Sáenz Peña (23/3/1892).

    El capítulo puede decir que Julio votaba con la mayoría del Partido Provincial.
21. **CORRECCIÓN — La «licencia de junio de 1893».** Este informe decía que su duración era «clave para saber si estuvo el 25/7». Era un permiso para retirarse de la sesión del 23/6/1893, por motivos privados urgentes. No implica ninguna ausencia posterior.
22. **CORRECCIÓN — Asistencia del 25/7/1893: de PENDIENTE a PROBADO.** Estuvo presente en la última sesión. El capítulo puede decir que estuvo en la última sesión regular de la Cámara, el 25/7, y en la reunión impedida del 16/8.
23. **PRECISIÓN — Qué se votó el 25/7/1893.** Fue una declaración contra el decreto del Poder Ejecutivo Nacional del 20/7/1893 **que intervino el Banco de la Provincia**, no contra «los decretos del PEN» en general. Se aprobó por 32 votos, sin votación nominal: no se puede decir cómo votó Julio.
24. **PRECISIÓN — Matiz en la línea de voto de 1893.** En la presidencia provisoria del 28/4/1893 votó por Carbonell contra Villamayor, en minoría con Lacasa, Pita, Muzlera y otros. En 1892 había votado por Villamayor. Sigue siendo del Partido Provincial, pero en 1893 no siempre votaba con el grupo de Villamayor.
25. **AGREGADO — Sin reelección en 1894.** No integra la Cámara elegida bajo la intervención (abril de 1894). Su vida parlamentaria terminó con la Legislatura de 1893.
26. **ALERTA — Hospital de Luján.** En 1893 la sociedad Hermanas de los Pobres ya era «dueña… de una manzana de tierra que le ha sido donada», según el propio Jordan. El dato de Udaondo, «en 1896, don Julio Jordán donó una manzana», hay que cotejarlo antes de usarlo.

---

## 7. Barrido total final

### 7.1 Qué se barrió
- **Mismo día, todas las cadenas.**
  - Cadenas: «Julio Jordán», «Julio Jordan», «Jordan, Julio», «Jordán, Julio», «Jordan (Julio)», «diputado Jordan», «escribano Jordan», «J. Jordan» y variantes de OCR (Jordau, Jordon, Iordan, Jordao).
  - Combinaciones: con Luján, Pilar, *La Verdad*, Unión Provincial, Unión Cívica, Cano y Agüero.
- **Repositorios con conexión:**
  - Internet Archive, texto completo y lectura de OCR: *La Prensa* 1888-1906, *La Nación* 1888, *El Quilmero*, *Fígaro*, *El Argentino*, *Fray Mocho*, *Caras y Caretas* y *Boletín Oficial*.
  - Fragmentos del buscador de Google Books.
  - normas.gba.gob.ar.
  - es.wikipedia (API).
  - Catálogo Koha del Senado PBA: habilitado al final de la corrida.
- **Nuevo en este barrido:** lo que entró en los bloques A-F (marcado «según el asistente» cuando no lo cotejé yo).

**Lo verifiqué yo** en los fragmentos de Google Books o en el OCR de IA:
- decreto de diplomas;
- proyecto Collado–Jordán;
- «El escribano está obligado…»;
- Primera de Hacienda 1893;
- licencias de 1892 y 1893;
- Hermanas de los Pobres;
- Udaondo 1939;
- *La Prensa* 3/8 y 14/8/1894;
- *Fray Mocho* n.º 832.

### 7.2 Fuera del período (para otros capítulos)
Todo según el asistente salvo *Fray Mocho* n.º 832, que verifiqué. Cotejar antes de usar.

| Fecha | Dato | Fuente | Estatus |
|---|---|---|---|
| 26/10/1873 | «Julio Jordan… Juan M. Jordan… escuela de varones de la Villa de Lujan» | Memoria del Departamento de Escuelas 1873 ([bIcVAAAAIAAJ](https://books.google.com/books?id=bIcVAAAAIAAJ)) | HIPÓTESIS FUERTE |
| 1887 | Comisión municipal de Luján: «Octavio Chaves, Vicente Jáuregui y Julio Jordan» | Registro Oficial PBA 1887 ([XEwoAQAAMAAJ](https://books.google.com/books?id=XEwoAQAAMAAJ)) | PROBADO |
| 1888 | Vocal de la Comisión Auxiliar de Inmigración de Luján y General Rodríguez | *La Prensa* 24/1/1888 | PROBADO |
| 1888 | *La Verdad*, Luján, «Director JULIO JORDAN» | Navarro Viola, *Anuario bibliográfico* ([RQNFAQAAMAAJ](https://books.google.com/books?id=RQNFAQAAMAAJ)) | PROBADO |
| 5/11/1889 | En el sitio de honor de la proclamación de la candidatura de Costa en Luján | *La Prensa* 5/11/1889 | PROBADO |
| 1890 | Consejo Escolar de Luján, «D. Julio Jordan» | *El Monitor de la Educación Común* ([_E5BAQAAIAAJ](https://books.google.com/books?id=_E5BAQAAIAAJ)) | PROBADO |
| 1895 | Suplente en las elecciones municipales de Luján | Registro Oficial PBA 1895 ([cJvAd5ZQ_usC](https://books.google.com/books?id=cJvAd5ZQ_usC)) | PROBADO |
| 1896 | Dona una manzana para el hospital de las Hermanas de los Pobres de Luján | Udaondo 1939 ([pLUJAQAAIAAJ](https://books.google.com/books?id=pLUJAQAAIAAJ)) | PROBADO como afirmación de Udaondo |
| 1904-1906 | Escribano Julio Jordán en Neuquén y en La Pampa (Depto. VIII) | *Boletín Oficial* 24/11/1904; Memoria de Justicia 1906 | Identidad sin probar |
| 1912-1913 | Escribano Julio Jordán en Avellaneda (Gral. Mitre 633) | Anuario Kraft | Identidad abierta (¿padre o hijo?) |
| 1928 | «Señor Julio Jordán, ex-diputado provincial y decano de los escribanos públicos del Territorio, con registro en Quemú-Quemú» | *Fray Mocho* n.º 832, «Notas de La Pampa» (IA `RevistaFrayMocho_832`) | PROBADO el texto (OCR verificado); une diputado y escribano de Quemú. No dice qué provincia: HIPÓTESIS FUERTE que sea la de Buenos Aires |
| 2/8/1935 | «señor Julio Jordán, Bmé. Mitre 37, Lujan (F. C. O.)» | *Boletín Oficial* 2/8/1935 | HIPÓTESIS |

Homónimos registrados:
- «J. M. Jordan (hijo)», secretario de la Cámara de Diputados en 1882;
- «Juan R. Jordan» (Pilar, 1893);
- «Julio M. Jordan», clase 1891 (Avellaneda, 1927);
- extranjeros: chilenos, uruguayos y bolivianos;
- el «detective marciano» de las historietas.

### 7.3 Lo que no se pudo barrer
- Página completa y PDF de Google Books (captcha de www.google.com).
- HathiTrust, Hemeroteca Digital BNE, Redalyc, Academia.edu y FamilySearch (403).
- Trapalanda, la Guía periodística de 1913 de la BNMM, Chronicling America, Gallica, Dialnet, SciELO, Wikisource y en.wikipedia (proxy).
- La Books API v1 de Google (429).
- **Al final de la corrida se habilitaron** `intranet.hcdiputados-ba.gov.ar`, `koha.senado-ba.gov.ar`, `sedici.unlp.edu.ar`, `cdsa.aacademica.org` y `digital.iai.spk-berlin.de`.
  - Solo se llegó a probar el catálogo del Senado. Tiene los DS de 1891 («38° Período Legislativo»), 1892 (39°) y 1893 (40°), lo que confirma la numeración de la sección C. Los tomos del Senado llevan otra serie: 30°, 31° y 32°.
  - Los otros sitios quedan para la próxima corrida: SEDICI y aacademica por la bibliografía de 1893, IAI por *Caras y Caretas*.

---

## 8. Segunda pasada (19/12/2026, tarde): sitios habilitados

Tras la habilitación de red se probaron los cinco sitios pendientes.

| Sitio | Qué se hizo | Resultado | Estatus |
|---|---|---|---|
| `intranet.hcdiputados-ba.gov.ar` (servidor de diarios de Diputados) | Patrón deducido del listado público: `diarios/diario{período, 3 dígitos}{reunión}.pdf` (ej. `diario0912.pdf` = período 91, reunión 2). Barrido de los períodos 001 a 089, reuniones 0, 1, 2, 3, 5 y 10, prefijos `diario` y `A_diario`: 1.068 URL. Nombres alternativos para 1891 (`diario1891`, `1891.pdf`, etc.) | Solo existen `diario0891`, `0892`, `0895` y `08910`, del **período 88 (La Plata, 6/5/1942)**, que no figuran en el listado público. Nada anterior. Los directorios `historico/`, `pdf/` y `documentos/` existen, pero su listado está prohibido (403) | **Negativo para 1891-1893.** Corrección menor: el servidor tiene diarios desde 1942, no desde 1946 |
| `koha.senado-ba.gov.ar` (catálogo de la Biblioteca del Senado) | Búsquedas «Diario de Sesiones 1891/1892/1893» | Catalogados «1891. 38° Período Legislativo», «1892. 39°», «1893. 40°» y la serie del Senado «30°/31°/32° Período legislativo» | PROBADO: confirma la numeración del Bloque C |
| `sedici.unlp.edu.ar` | El buscador web responde con un control anti-bots (HTTP 418): **no se lo esquivó**. Se usó su interfaz OAI-PMH (oficial, para cosecha): sets *Trabajos y Comunicaciones* (701 registros), *Anuario IHA* (483) e *Historia de la UNLP* (89) | Cuatro piezas pertinentes, descargadas por Memoria Académica FaHCE (ver abajo) | Hecho |
| `cdsa.aacademica.org` | — | Redirige a `www.aacademica.org`, que no está habilitado | **Bloqueado** (no se reintentó por otros hosts) |
| `digital.iai.spk-berlin.de` (IAI Berlín) | Búsqueda por RSS y API del visor Goobi | El buscador está detrás de un control anti-bots (Anubis): **no se lo esquivó**. La interfaz OAI-PMH responde, pero solo da metadatos, sin texto completo | **Bloqueado para texto completo.** *Caras y Caretas* y *Fray Mocho* se leyeron por Internet Archive (sección 7) |

**Bibliografía bajada** (licencia CC BY-NC-SA, copias en `fuentes/bibliografia/`):

| Pieza | Memoria FaHCE | ¿Nombra a Julio Jordán? | Qué aporta |
|---|---|---|---|
| Debenedetti, E. C., «La ciudad de La Plata y los hechos revolucionarios de 1893», *Trabajos y Comunicaciones* 21 (1972): 59-82 | [pr.1087](https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.1087/pr.1087.pdf) | No (cero en `Jord`, `Luján` solo por el río) | Ver la lista que sigue |
| Barba, F. E., «El gobierno de Guillermo Udaondo: la Unión Cívica Nacional en el gobierno de Buenos Aires», *Anuario IHA* 3 (2003) | [pr.3095](https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.3095/pr.3095.pdf) | No | Elecciones de 1894 y la Unión Provincial (reunión del 22/9 presidida por Pellegrini). Julio no aparece entre los nombres citados: E5 sigue PENDIENTE |
| Canciani, L., «Entre la ley y la práctica: la intervención de los comandantes de la Guardia Nacional en los procesos electorales (provincia de Buenos Aires, 1876-1900)» (2019) | [pr.9382](https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.9382/pr.9382.pdf) | No | Marco para entender el papel electoral de un comandante militar de partido como **Juan R. Jordan** (Pilar, 1893) |
| Barba, F. E., «Una constante en la política bonaerense: fraudes y componendas… (1890-1906)», *Anuario IHA* 4 (2004) | [pr.3246](https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.3246/pr.3246.pdf) | Solo «Pastor Jordán» (1898) | Ya citado |

**Lo que aporta Debenedetti** (fuente secundaria):
- La sanción de la intervención en el Congreso fue el 10/8/1893, por 50 votos contra 5 en Diputados de la Nación y por unanimidad en el Senado (cita el DS de Diputados de la Nación de 1893, p. 390).
- Bosch ocupó la Legislatura el 14/8.
- Olivera asumió el 18/8 (confirma la cronología).
- Da signaturas del AHPBA para el pedido de archivo: Ministerio de Gobierno, C. 8, A. 5, l. 5 y l. 8 (expedientes 1256 y 914).
- **No menciona** la sesión de Diputados del 25/7 ni la reunión impedida del 16/8.

**Queda pendiente:** Barba, «El acuerdo político de 1891 y la candidatura presidencial del doctor Luis Sáenz Peña» (SEDICI, handle 10915/11602). No apareció en el buscador de Memoria. Serviría para saber si la junta de Luján del 17/1/1892 trabajaba por **Roque** o por **Luis** Sáenz Peña: el OCR de *La Prensa* no deja leer el nombre de pila. *Actualización:* el voto de Jordan por Roque en la Asamblea del 23/3/1892 (sección 9) inclina la balanza hacia Roque.

---

## 9. Tercera pasada (19/12/2026, noche): Diarios de Sesiones de 1891 y 1892 completos

**Material.** Usted subió a la carpeta de Drive «Diputados PBA» tres PDF bajados de Google Books. Los descargué con el enlace público de la carpeta.

| Archivo en Drive | Qué es | Páginas | Cobertura | Observación |
|---|---|---|---|---|
| `Diario_de_Sesiones.pdf` (id `1pdxzCpk…`) | DS Diputados PBA **1891** (período XXXVIII) | 1.029 | 24/4/1891 a 15/2/1892, más el mensaje del 1/5/1891 y la Asamblea del 23/3/1892 | Capa de texto de Google, legible |
| id `1s81qbpY…` | DS Diputados PBA **1892** (período XXXIX) | 599 | 20/4/1892 a 31/1/1893 | Usado para el análisis |
| id `1J9j-TMB…` | El **mismo tomo de 1892**, escaneado otra vez | 597 | Igual | Duplicado: no aporta nada |
| — | DS **1893** (`51E7AQAAMAAJ`) | — | — | **No está en la carpeta** |

**Método.**
- `pdftotext`, en modo crudo y en modo `-layout`.
- Búsqueda de `Jord[aá]n` con guiones de fin de línea unidos, y asignación de cada página a su sesión por la cabecera impresa.
- Las listas de presentes y ausentes se separaron de las menciones sustantivas.
- Cada cita del informe se releyó en el texto de la página. La paginación se da doble, impresa y del PDF. Las columnas del OCR a veces se mezclan: las citas largas hay que cotejarlas con la imagen antes de publicarlas.
- **Corrección de método:** el primer índice automático asignó mal algunas fechas en los tramos sin cabecera. La votación nominal pedida por Jordan, por ejemplo, salía como del 26/8/1892 y es del **9/9/1892**. Todas las fechas de este informe se revisaron contra la cabecera de la página o la anterior más próxima.

**Resultado, en una línea por tema** (el detalle está en los bloques C2 a C6):

| Tema | Hallazgo | Dónde (impresa / PDF) | Estatus |
|---|---|---|---|
| Diploma | Art. 1 del dictamen de Poderes: «…José V. Martinez, Luis Lacasa, Julio Jordán y Narciso Agüero» (28/4/1891) | 1891, PDF p. 15 | PROBADO |
| Comisión 1891 | Reglamento (22/5/1891) | 1891, p. 96 / 103 | PROBADO |
| Comisión 1892 | Segunda de Legislación (10/5/1892) | 1892, p. 22 / 29 | PROBADO |
| Proyecto propio | Collado–Jordán, título de escribano (2/6/1891); despacho (30/6); considerado (24/7); debate en particular (25/8) | 1891, pp. 134-135, 238, 351-352, 457-459 | PROBADO |
| Proyecto propio | Cobro sin multa de Contribución Directa y Patentes (3/5/1892), fundado por Jordan; pasa a comisión | 1892, pp. 13-15 / 20-22 | PROBADO |
| Firma colectiva | Pedido de extraordinarias sobre la ley del Banco Hipotecario (30/12/1891) | 1891, p. 923 / 932 | PROBADO |
| Luján | Exposición de Jacinto Sein (29/7/1891), moción Niño rechazada (4/8/1891) | 1891, pp. 388-396 / 395-403 | PROBADO |
| Discursos | Estreno (25/8/1891); Justicia de Paz rentada (5/8/1892) | 1891, pp. 457-459; 1892, pp. 207-213 | PROBADO |
| Votaciones nominales | Minuta Lamela (7/7/1891); presidente Villamayor (28/4/1892); senador Roque Sáenz Peña (23/3/1892) | Ver C5 | PROBADO |
| Licencias y ausencias | Licencia de seis sesiones, «un mes» (2/12/1892); ausencias con aviso | Ver C6 | PROBADO |
| Familia u homónimo | Lista de pensiones: «Juan M. Jordan, ley 6 de Setiembre de 1887… 300» (sesión del 28/10/1891) | 1891, p. 802 / 811 | Dato bruto. **No es Julio.** Queda para el capítulo de Juan M. |
| Pista para F4 | Diputado **Horacio Harilaos** (1892) y la denunciante «Rosa Perón de Hartiaos» (1894) | 1892, PDF pp. 13, 16, 502 | HIPÓTESIS |

**Lo que estos dos tomos no tienen:**
- todo 1893: la licencia de junio, la sesión del 25/7, las Hermanas de los Pobres, los contadores;
- el voto individual de las leyes de escribanos y del Registro de la Propiedad, que se votaron por signos;
- cualquier debate sobre su nombramiento en el Banco Hipotecario (negativo, ver F4).

**Extractos guardados:** `fuentes/ds_diputados/`.
- Hay un archivo por sesión con el texto de cada página citada, por ejemplo `DS1891_pdf0395_04-08-1891_mocion-Nino-exposicion-Sein.txt`.
- Hay dos índices con todas las apariciones de «Jordan» por página y sesión.
- No subí los PDF completos (60 a 113 MB cada uno): quedan en su Drive.

---

## 10. Cuarta pasada (19/12/2026, noche): Diario de Sesiones de 1893 completo

**Material.** «Diario_de_Sesiones (3).pdf» de la carpeta de Drive (id `1lSMvnnR…`, 162 MB, 1.663 pp.), escaneo de Google Books `51E7AQAAMAAJ`. El tomo trae dos Legislaturas:
- PDF pp. 1-248: **período XL**, del 25/4/1893 al 25/7/1893, en 20 sesiones. Es todo lo que sesionó la Cámara de 1893.
- PDF pp. 249-1663: **Legislatura de 1894**, elegida bajo la intervención, desde la primera sesión preparatoria del 20/4/1894.

**Método.** El mismo de la sección 9:
- `pdftotext` crudo y `-layout`;
- índice de `Jord[aáà]n`: 40 apariciones, 39 en 1893 y 1 en 1894;
- fecha de cada página por su cabecera;
- relectura de cada cita en la página.

**Resultado:**

| Tema | Hallazgo | Dónde (impresa / PDF) | Estatus |
|---|---|---|---|
| Asistencia al cierre | **Presente el 25/7/1893** | p. 201 / 216 | PROBADO |
| Qué se votó el 25/7 | Declaración contra el decreto nacional del 20/7 que intervino el Banco de la Provincia; «afirmativa de 32 votos» | pp. 201-213 / 216-228 | PROBADO |
| Licencia de junio | Permiso para retirarse de la sesión del 23/6/1893, por «motivos privados, poderosos» | pp. 105-107 / 120-122 | PROBADO |
| Asistencia de 1893 | Presente en 16 de 20 sesiones; 3 ausencias sin aviso (5/5, 23/5, 2/6) y 1 con aviso (4/7) | Listas de cada sesión | PROBADO |
| Mesa de 1893 | Llanos presidente, Carbonell vicepresidente 1.º, Quiroga vicepresidente 2.º (28/4/1893) | p. 15 / 20 | PROBADO |
| Votación nominal | Presidente provisorio, 28/4/1893: por Romero; en el desempate, por Carbonell | pp. 14-15 / 18-20 | PROBADO |
| Comisión | Primera de Hacienda (5/5 y 19/5/1893) | p. 21 / 26; PDF p. 38 | PROBADO |
| Proyecto propio | Hermanas de los Pobres de Luján, 10.000 pesos (19/5/1893); sin despacho | pp. 31-32 / 36-37 | PROBADO |
| Proyecto propio | Contadores públicos (14/7/1893); sin despacho | pp. 179-180 / 193-195 | PROBADO |
| Intervenciones | Condolencia por Ramos Mejía (16/5); constancia de voto sobre la ley de Justicia de Paz (20/6) | PDF pp. 33, 102 | PROBADO |
| 16/8/1893 | No figura en el DS: el tomo salta al 20/4/1894 | — | Negativo |
| 1894 | No está entre los 13 electos de la 1.ª sección ni en ninguna lista de la Cámara de 1894 | PDF p. 255 y siguientes | PROBADO (negativo) |

**Extractos:** `fuentes/ds_diputados/DS1893_*.txt` (14 archivos) e `indice_menciones_Jordan_DS1893.txt`.

---

## Anexo A — Resultados negativos y bloqueos

### A.1 Tabla de resultados negativos

| Corpus | Cadena | Años | Resultado |
|---|---|---|---|
| *La Prensa*, 564 números (1/4/1891-31/12/1893, Internet Archive) | `Jord[aáà]n`, `Jordau`, `Jordon`, `Iordan`, `Yordan`, `Jordun`, `Jordao`, `Jord..n`, con guiones de fin de línea unidos | 1891-1893 | 106 coincidencias. Las de Julio están en el informe. Las demás son el R. P. Camilo Jordán, López Jordán, Juan Manuel Jordán (contador, avisos), Juan R. Jordán (Pilar), Pastor Jordán, Vicente R. Jordán y otros |
| *La Prensa*, mismo corpus | Jordan dentro de nóminas de comisiones (`Comision de Legislacion/Hacienda/Peticiones/Poderes…`, `comisiones permanentes`) | 1891-1893 | 0. Sí aparece en el DS 1893 (Primera de Hacienda): la prensa no publicaba las nóminas completas |
| *La Prensa*, julio a octubre de 1893 | «Julio Jordan» (lectura del asistente) | 1893 | 0. Corrección propia: el 17/8/1893 aparece «Julia Jordan» (OCR) en la lista de diputados |
| *La Prensa*, 28/4/1891 | `Jord` y variantes | 1891 | 0 por la búsqueda automática. **Corrección:** la lectura manual encontró «Julodordas» (= Julio Jordan) en el art. 1 del dictamen. Moraleja: el cero de una búsqueda por cadena en este OCR no es concluyente |
| *La Prensa*, 20/3/1891 (lista del Partido Provincial) | `Jord` | 1891 | 0 (OCR ilegible) |
| *La Prensa*, sesión del 25/7/1893 | `Jord` | 1893 | 0 (lista de asistentes ilegible) |
| *La Prensa* | `La Verdad` + Luján / imprenta | 1891-1893 | 0 pertinente |
| *Boletín Oficial* de la Nación, 58 números (6/7-3/10/1893) | `Jordan`, `Jordau`, `Iordan` | 1893 | Solo causas judiciales de la Capital y el R. P. Camilo Jordán |
| Búsqueda de texto completo de Internet Archive | `"Julio Jordan"`, `"Julio Jordán"`, `"diputado Jordan"`, `"escribano Jordan"` | todos | Ruido: «Julio Jordán» es el nombre del Detective Marciano en historietas traducidas. Nada de 1891-1893 |
| Búsqueda de texto completo de Internet Archive | `"diputado Jordan"` | todos | 21 resultados, ninguno de Buenos Aires 1891-1893 |
| Búsqueda de texto completo de Internet Archive | `"Gabino Cueli" "Horacio Calderon" Jordan` | todos | 0 |
| Metadatos de Internet Archive | *Registro Oficial* / *Memoria de Gobierno* de Buenos Aires | 1889-1895 | 0 |
| hcdiputados-ba.gov.ar, página `libros` | Diarios de Sesiones anteriores a 1946 | 1891-1893 | 0: el listado empieza el 8/5/1946 (período 90) |
| hcdiputados-ba.gov.ar | Nóminas históricas de presidentes | — | No existen en el sitio |
| normas.gba.gob.ar | Leyes con sanción entre el 1/6/1893 y el 1/6/1894 | 1893-94 | 0 (de la 2495 se salta a la 2496, promulgada el 2/6/1894) |
| Búsqueda web estándar y ampliada | `"Julio Jordan" diputado provincial Buenos Aires 1891` | — | 0 |
| Búsqueda web | `elecciones 29 de marzo de 1891 provincia de Buenos Aires diputados "primera sección"` | — | 0 directo (solo leyes posteriores y el artículo de 1908) |
| Búsqueda web | Cucchi y Rojkind, *Prohistoria* 38 | — | 0 (no localizado) |
| Sommariva, *Historia de las intervenciones federales*, v. 1 | Buenos Aires 1893 | — | No cubre 1893 |
| DS Diputados PBA 1891, completo (1.029 pp.) | `Nolasco`, `escribanía del Banco Hipotecario`, `escribano del Banco`, `incompatib` | 1891-92 | 0 sobre la escribanía de Jordan en el Banco Hipotecario |
| DS Diputados PBA 1891 y 1892, completos | `votacion nominal` / `verifica la votacion nominal` | 1891-93 | Solo 4 votaciones nominales pertinentes (C5). En la del impuesto mobiliario de noviembre de 1891 Jordan no figura en ninguna lista |
| DS Diputados PBA 1891 y 1892 | `Jord[aá]n` (otros Jordán) | 1891-93 | Ningún otro Jordán diputado. Solo «Juan M. Jordan» en la lista de pensiones de 1891 |
| Carpeta de Drive «Diputados PBA» | DS 1893 | 1893 | En la primera revisión no estaba; apareció después como «Diario_de_Sesiones (3).pdf». Los dos PDF de 1892 son el mismo tomo |
| DS Diputados PBA 1893-1894, completo (1.663 pp.) | `Jord[aáà]n` en la Legislatura de 1894 (PDF pp. 249-1663) | 1894 | 0 diputados Jordán. Solo la metáfora «el Jordan que purifique…» (10/10/1894) |
| DS Diputados PBA 1893 | Sesiones posteriores al 25/7/1893 | 1893 | 0: no hay acta del 16/8/1893 ni de ninguna otra reunión hasta el 20/4/1894 |
| DS Diputados PBA 1893 | Despacho o sanción de los proyectos de las Hermanas de los Pobres y de los contadores | 1893 | 0: no vuelven a aparecer después de presentados |
| DS Diputados PBA 1893 | Votación nominal de la declaración del 25/7/1893 | 1893 | No hubo: «afirmativa de 32 votos» |

### A.2 Repositorios bloqueados

No cuentan como cero: hay que reintentarlos desde otra red o en persona.

- `intranet.hcdiputados-ba.gov.ar`, `koha.senado-ba.gov.ar` y `sedici.unlp.edu.ar`: habilitados y probados en la segunda pasada (sección 8). Quedan fuera de esta lista.
- `cdsa.aacademica.org`: «Gobernabilidad… 1880-1904».
- `trabajosycomunicaciones.fahce.unlp.edu.ar` y `congresos.fahce.unlp.edu.ar`: Hirsch, sobre elecciones de 1890-1898.
- `www3.hcdn.gob.ar` y `bcn.gob.ar`.
- `digital.iai.spk-berlin.de`: *Caras y Caretas*, *PBT*, *Fray Mocho*.
- `trapalanda.bn.gov.ar` y `catalogo.bn.gov.ar`.
- HathiTrust (403), FamilySearch (403), Hemeroteca Digital de la BNE (403), Redalyc (403), Dialnet (503) y API de Google Books (429).
- Imágenes de página de Internet Archive (`ia8xxxx.us.archive.org`).
- Wikisource y en.wikipedia.
- OldNews: la portada responde, pero no se buscó (requiere sesión). Rige la regla de fechas.

---

## Anexo B — Próximos pasos, por prioridad

### Primero: web desde la PC del proyecto
0. **Bajar en PDF los tomos de Google Books**, con un navegador común: hay que pasar un captcha. **Hecho para 1891 y 1892** (sección 9). **Hecho también para 1893** (sección 10). Quedan los dos tomos del Senado, si hiciera falta.
   - Diputados: [C1E7AQAAMAAJ](https://books.google.com/books?id=C1E7AQAAMAAJ) (1891), [2lA7AQAAMAAJ](https://books.google.com/books?id=2lA7AQAAMAAJ) y [2oQ_AQAAMAAJ](https://books.google.com/books?id=2oQ_AQAAMAAJ) (1892), [51E7AQAAMAAJ](https://books.google.com/books?id=51E7AQAAMAAJ) (1893).
   - Senado: [Ul4lAQAAIAAJ](https://books.google.com/books?id=Ul4lAQAAIAAJ) y [314lAQAAIAAJ](https://books.google.com/books?id=314lAQAAIAAJ).
   - Registro Oficial: [xk0oAQAAMAAJ](https://books.google.com/books?id=xk0oAQAAMAAJ) (1891), [2FMoAQAAMAAJ](https://books.google.com/books?id=2FMoAQAAMAAJ) (1892) y [T1UoAQAAMAAJ](https://books.google.com/books?id=T1UoAQAAMAAJ) (1893).
   - Orzali: [nb1AAQAAMAAJ](https://books.google.com/books?id=nb1AAQAAMAAJ).

   Con eso se resuelven C2-C6 y D1:
   - comisiones de 1891 y 1892;
   - votaciones nominales;
   - el discurso completo del 25/8/1891;
   - la sesión del 30/10/1891;
   - la duración de la licencia de junio de 1893 y la asistencia del 25/7/1893;
   - el resultado de los proyectos de las Hermanas de los Pobres y de los contadores.

   Guardar los PDF en `fuentes\` como `1891_DS-Diputados-PBA_tomo.pdf`, etc.

### Por correo
1. **Dirección de Información Legislativa** (infoleg@hcdiputados-ba.gov.ar), ya en curso. Pedido concreto, en este orden:
   - Diario de Sesiones de la sesión del 28/4/1891 (dictamen de la Comisión de Poderes: los 13 electos de la 1.ª sección) y del 30/4/1891 (juramento y autoridades).
   - Sesión de integración de comisiones de mayo de 1891, 1892 y 1893.
   - ~~Sesiones del 4/8/1891, del 25/8/1891 y de septiembre de 1891~~: ya resueltas con el tomo de Google Books (sección 9). Se pueden sacar del pedido.
   - ~~Sesión del 25/7/1893~~: resuelta con el tomo de Google Books (sección 10).
   - Acta o constancia de la reunión del **16/8/1893**.
   - Índice de oradores y de proyectos de 1891-1893, si existe.
2. **Biblioteca del Senado PBA** (refbiblio@senado-ba.gov.ar): de qué fuente sacan «cese 25/7/1893 por intervención». ¿Ficha interna, Diario de Sesiones o compilación? Eso confirma o descarta la lectura de E2.
3. **Archivo Histórico de la Provincia (AHPBA, La Plata):**
   - *Registro Oficial* 1891: decreto del 27/2/1891.
   - *Registro Oficial* 1893: decreto de Costa e Irigoyen sobre solares, decretos de Olivera del 28/8/1893 y resolución de López del 24/11/1893.
   - Expediente de concesión de la escribanía del Banco Hipotecario (septiembre de 1891).
4. **Museo y Archivo de Luján / Municipalidad de Luján:** actas del Concejo Deliberante de julio de 1891, por la elección municipal y la exposición del presidente municipal al comisario. Prensa de Luján de 1891: ¿el «diario de Lujan» citado por Niño es *La Verdad* u otro?
4b. **Departamento Histórico Judicial de la SCBA / AHPBA:** la causa criminal contra el escribano Julio Jordan (juez Alcorta, 1893-1894, perforación de cédulas del Banco Hipotecario y causa del Banco Constructor de La Plata). Interesan la sentencia, la apelación y la pena efectiva.
4c. **Colegio de Escribanos de La Pampa:** legajo del registro de Quemú-Quemú, para atar al escribano con el ex-diputado.
5. **Colegio de Escribanos de la PBA y Archivo de Tribunales de Mercedes:** protocolos del Registro N.º 1 de Luján, 1891-1893. Quién firma y si hay regente.

### En persona en La Plata
6. **Dirección de Información Legislativa:** consulta sin turno, en diciembre de 8 a 20 h y en enero de 9 a 15 h. Llevar la lista del punto 1 y fotografiar:
   - las páginas de la sesión del 4/8/1891;
   - las páginas de la sesión del 25/8/1891;
   - las nóminas de comisiones.
7. **Biblioteca del Senado:** Diarios de Sesiones impresos (mismo listado) y *Leyes del Estado y Provincia de Buenos Aires*, períodos XXXVIII-XL.
8. **AHPBA:** ver el punto 3.

### Por web, desde una red sin bloqueos
9. **Internet Archive desde la PC del proyecto: imágenes de *La Prensa*** para cotejar las citas. Prioridad: 25/3, 29/3 y 28/4/1891; 5/8, 26/8 y 17/9/1891; 31/1 y 25/3/1892; 23/7, 26/7 y 17/8/1893; 25/11 y 11/12/1893. URL: `https://archive.org/details/LaPrensa_BuenosAires_AAAAMMDD`.
10. **HathiTrust y Google Books:** *Leyes del Estado y Provincia de Buenos Aires* y *Registro Oficial* 1891-1893; Navarro Viola, *Anuario de la prensa argentina* (1896), por la imprenta de *La Verdad*.
11. **IAI Berlín:** *Caras y Caretas* y *Fray Mocho*, para la retrospectiva («ex-diputado provincial»).
12. **SEDICI y cdsa.aacademica:** las dos piezas sobre 1893 y la de Hirsch sobre elecciones.
13. **FamilySearch con sesión:** bautismos de hijos de Julio Jordán y Josefa Cano, 1891-1893 (Luján y La Plata).
14. **Hemeroteca de la BNMM:** *El Día* y *La Mañana* de La Plata, 26/7 y 17/8/1893. Son una segunda fuente para la sesión del 25/7 y la protesta del 16/8.

### Frentes nuevos que abrió esta corrida
- Elección municipal de Luján de 1891 y el choque con el presidente municipal.
- Escribanía del Banco Hipotecario (1891-1893): ¿hasta cuándo?
- Decreto del 23/7/1893 sobre donación de solares: ¿qué pueblo era?
- Juan R. Jordan, comandante militar del Pilar en 1893: ¿parentesco?
- Vicente A. Merlo, secretario del Senado y co-delegado de Julio en la Unión Provincial.
- La candidatura Sáenz Peña en Luján (enero de 1892). Ahora inclinada hacia Roque por el voto del 23/3/1892.
- **Jacinto Sein**, presidente del Concejo Deliberante de Luján en 1891, y la **acusación criminal** que Jordan anunció en *La Nación* contra la autoridad municipal (julio de 1891). Buscar *La Nación* del 4/8/1891 y las actas del Concejo de Luján.
- Los acompañantes de Jordan en el Concejo: Palacios (Mariano, Edelmiro, Luis), Pavón, González (Saturnino, Sinforiano), Correa y Leal. Sirven para cruzar con padrones y con la red electoral de Luján.
- **Horacio Harilaos / Rosa Perón de «Hartiaos»** (ver F4).
- **Un «Miguel Cano» entre los acompañantes de Jordan en el Concejo de Luján** (28/7/1891, DS 1891, PDF p. 398). Lleva el apellido de su esposa, Josefa Cano. HIPÓTESIS de que sea un pariente político: el nombre solo no identifica a nadie. Cruzar con FamilySearch y padrones de Luján.
- **«Juan M. Jordan»**, pensionado por la ley del 6/9/1887 (DS 1891): para el capítulo correspondiente.

---

## Anexo C — Fuentes

### Fuentes primarias usadas

| Fuente | Fecha del documento | Repositorio y signatura o enlace | Qué se usó |
|---|---|---|---|
| Biblioteca del Senado PBA, Referencia | Mail del 17/12/2026 | Gmail del Capitán | Elección, incorporación y cese |
| Dirección de Información Legislativa, Diputados PBA | Mail del 18/12/2026 | Gmail del Capitán | Diarios no digitalizados; consulta presencial |
| *La Prensa* (Buenos Aires) | 28/2/1891-11/12/1893 | Internet Archive, colección `la-prensa`, `LaPrensa_BuenosAires_AAAAMMDD` | Ver las fechas en el cuerpo y en `fuentes/la-prensa_ocr/` |
| *Leyes del Estado y Provincia de Buenos Aires*, períodos XXXVII-XLI | 1890-1894 | Escaneos en normas.gba.gob.ar (fichas en la tabla de la sección 4) | Leyes 2399 y 2403-2496, firmas y fechas |
| Constitución de la Provincia de Buenos Aires (1889) | Edición de 1898 | https://archive.org/details/constitucinnaci00argegoog | Arts. 65, 73, 78, 79 y 82 |
| *Intervenciones del Gobierno Federal en las provincias* (Ministerio del Interior) | 1904, t. I | https://archive.org/details/intervencionesd00integoog | Ley 2947 y decreto de Olivera (pp. 462-464, verificado). Lo demás, según el asistente |
| *Colección de leyes y decretos militares*, t. 3 | 1898 | https://archive.org/details/coleccindeleye03domiuoft | Decretos de desarme del 8/7 y 25/7/1893 |
| *Boletín Oficial* de la República Argentina | Julio a octubre de 1893 | Internet Archive, `Boletin_Oficial_Republica_Argentina_1ra_seccion_AAAA-MM-DD` | Debate y sanción de la intervención |
| *Oratoria argentina*, t. IV (N. Carranza) | — | https://archive.org/details/oratoriaargenti01carrgoog | Telegrama de Costa del 30/7 y renuncia del 5/8/1893 |
| Julio A. Costa, *Hojas de mi diario* | 1929 | https://archive.org/details/hojasdemidiariod00cost | Memoria tardía del rechazo de la intervención el 30/7 |
| *Diario de Sesiones de la Cámara de Diputados de la Provincia de Buenos Aires*, 1891 (período XXXVIII) | 24/4/1891-15/2/1892 y Asamblea del 23/3/1892 | Google Books [C1E7AQAAMAAJ](https://books.google.com/books?id=C1E7AQAAMAAJ); PDF en el Drive del Capitán | Ver sección 9; extractos en `fuentes/ds_diputados/` |
| *Diario de Sesiones de la Cámara de Diputados de la Provincia de Buenos Aires*, 1892 (período XXXIX) | 20/4/1892-31/1/1893 | Google Books [2lA7AQAAMAAJ](https://books.google.com/books?id=2lA7AQAAMAAJ) / [2oQ_AQAAMAAJ](https://books.google.com/books?id=2oQ_AQAAMAAJ); PDF en el Drive del Capitán | Ver sección 9 |
| *Diario de Sesiones de la Cámara de Diputados de la Provincia de Buenos Aires*, 1893 (período XL) y 1894 | 25/4/1893-25/7/1893; Legislatura de 1894 desde el 20/4/1894 | Google Books [51E7AQAAMAAJ](https://books.google.com/books?id=51E7AQAAMAAJ); PDF en el Drive del Capitán | Ver sección 10 |
| *Adhesiones á la venta de los ferro-carriles de la provincia* | La Plata, 1889 | https://archive.org/details/adhesioneslave00gonn | «Julio Jordán» firmando desde Luján a favor de Paz (fuera de período; HIPÓTESIS FUERTE) |

### Bibliografía secundaria consultada
- Barba, F. E. y Mamblona, M. del C., «El gobierno de Ignacio D. Irigoyen…», *Anuario IHA* 1 (2000), https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.2909/pr.2909.pdf. Trata 1908: no aplica.
- Barba, F. E., «Una constante en la política bonaerense: fraudes y componendas (1890-1906)», *Anuario IHA* 4 (2004), https://www.memoria.fahce.unlp.edu.ar/art_revistas/pr.3246/pr.3246.pdf

### Huecos abiertos
- Diario de Sesiones de Diputados: los tres tomos, 1891-1893, ya están leídos. Falta cotejar las citas largas con la imagen.
- *Registro Oficial* 1891 y 1893.
- Prensa de La Plata (*El Tribuno*, *El Día*) y de Luján.
- *La Nación* 1891-1893: no se localizó digitalizada en un repositorio accesible.
- Cucchi y Rojkind (*Prohistoria* 38).
- Hirsch, sobre elecciones de 1890-1898.

---

## Anexo D — Registro de consultas
Está en `registro_de_consultas.md`, en esta misma carpeta.
