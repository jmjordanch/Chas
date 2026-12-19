# Registro de consultas: Julio Jordán, diputado 1891-1893

Corrida del 18-19/12/2026, desde un contenedor en la nube. Las fechas de los documentos se tomaron siempre de la cabecera o del cuerpo, nunca de metadatos.

## 1. Correo y Drive del proyecto (solo lectura)
- Gmail: hilo de la Biblioteca del Senado PBA, Referencia (17/12/2026). Dato: electo el 29/3/1891 por la 1.ª sección, incorporado el 28/4/1891, «cese 25 de julio de 1893 (por intervención)».
- Gmail: respuesta de la DIL de Diputados (18/12/2026). Dato: no digitalizado; consulta presencial.
- Drive: búsqueda «Capítulo IV», «Julio Jordán diputado». Resultado: no se halló el borrador del Capítulo IV.

## 2. Barridos de corpus completos
| Corpus | Alcance | Método | Resultado |
|---|---|---|---|
| *La Prensa*, Internet Archive (`LaPrensa_BuenosAires_AAAAMMDD`) | 564 números, del 1/4/1891 al 31/12/1893 (todos los disponibles) | Texto `_djvu.txt` descargado; regex `Jord[aáà]n\|Jordau\|Jordon\|Iordan\|Yordan\|Jordun\|Jordao\|Jord..n` tras unir los guiones de fin de línea | 106 coincidencias, clasificadas a mano |
| *La Prensa*, febrero y marzo de 1891 | Números disponibles del 21/2 al 31/3/1891 | Ídem, más lectura de las listas | Listas del 24/3, 25/3 y 29/3; resultado del 31/3 |
| *La Prensa*, julio a octubre de 1893 | Números disponibles | Lectura diaria de «Cosas de La Plata» y la crónica política | Cronología del Bloque E |
| *Boletín Oficial* de la Nación | 58 números, del 6/7 al 3/10/1893, y mayo de 1894 | Regex `Jordan` y variantes, y lectura de la intervención | Sin Julio; Ley 2947 |
| normas.gba.gob.ar | Leyes 2380 a 2518 (1890-1894) | Listado por año, ficha y PDF del texto original; OCR (tesseract, español) de la primera y las dos últimas páginas | Tabla de 93 leyes; firmas y fechas de sanción |
| *Intervenciones del Gobierno Federal* (1904), t. I | Texto completo | Lectura de la parte de Buenos Aires de 1893 | Ley 2947 y decreto de Olivera |

**Advertencia.** La búsqueda por cadena no encontró «Jord» en el dictamen del 28/4/1891. La lectura manual halló «Julodordas» (= Julio Jordan). Un cero automático en este OCR no es concluyente.

## 3. Búsqueda de texto completo de Internet Archive (`fts`)
Resultado general: ruido. «Julio Jordán» es el nombre del Detective Marciano en historietas traducidas y las comillas parecen ignorarse. No aportó nada de 1891-1893. Cadenas probadas:

```
"Agüero" "Jordan" "veintinueve de Marzo"
"Alguien ha dicho, señor Presidente, al hablar por primera vez"
"Anuario de la prensa argentina" Lujan
"Collado y Jordan"
"D. Julio Jordan"
"Diario de sesiones" "Cámara de Diputados" provincia Buenos Aires 1893
"Diputado Jordan" "proyecto"
"Diputado Jordan" 1892
"Diputado Jordan" 1893
"Diputado Jordan" Lujan Julio 1891 sesion
"Diputado Jordan" barra
"Diputado Provincial señor Julio Jordan"
"Diputados Collado y Jordan"
"Dollera" "La Verdad"
"Eduardo Saenz" "Juan J. Castro" "Sebastian"
"Escribano Jordan" Suprema Corte 1898
"Fray Mocho" Quemú Jordán 1928
"Hermanas de los Pobres" Lujan 1893
"Hermanas de los Pobres" Lujan subvencion ley
"J. Jordan" diputado
"JORDAN" 1893 diputados "Presidencia del señor"
"Jordan (Julio)"
"Jordan" "Banco Hipotecario" escribano cancelacion cedulas
"Jordan" "Battilana" "Casal" 1892 proyecto
"Jordan" "Botet" Lujan
"Jordan" "Comision de Agricultura" 1891
"Jordan" "Comision de Asuntos Municipales"
"Jordan" "Comision de Hacienda" 1891
"Jordan" "Comision de Instruccion" diputados
"Jordan" "Comision de Legislacion" 1891
"Jordan" "Comision de Milicia"
"Jordan" "Comision de Negocios Constitucionales"
"Jordan" "Comision de Obras Públicas" 1891
"Jordan" "Comision de Peticiones"
"Jordan" "Comision de Poderes" 1891
"Jordan" "Comision de Presupuesto" 1891
"Jordan" "Comision de" 1893 diputados
"Jordan" "Concejo Deliberante" Lujan
"Jordan" "Conesa" escribanos designanse
"Jordan" "Justo" "Lacasa" 1892
"Jordan" "Leanes" licencia
"Jordan" "Lujan" 1893 ciudad "Senado y Cámara"
"Jordan" "Lujan" diputado 1892
"Jordan" "Narciso Agüero" "Eduardo Saenz"
"Jordan" "Narciso Agüero" "Luis Lacasa" 1893
"Jordan" "Niño" Lujan diputado
"Jordan" "Niño" diputado carta prensa
"Jordan" "Obligado" incidente diputado
"Jordan" "Pita" "Segunda de Hacienda"
"Jordan" "Pizarro" Lujan municipal 1891
"Jordan" "Pizarro" incidente "Concejo Deliberante" Lujan "Diputado"
"Jordan" "Ugalde" "Muzlera" escribano
"Jordan" "Union Provincial" Pilar
"Jordan" "Union Provincial" delegado
"Jordan" "comision de" diputados 1891 Buenos Aires
"Jordan" "comision de" diputados 1892
"Jordan" "incidente" diputado Lujan 1891
"Jordan" "intervencion nacional" 1893 diputados
"Jordan" "primera seccion electoral" 1891
"Jordan" 1891 "Peticiones" diputados
"Jordan" 1891 comisiones "Legislacion" "Hacienda" integran
"Jordan" 1892 "Comision de" diputados provincia Buenos Aires La Plata
"Jordan" 1892 comisiones nombradas
"Jordan" 1893 "Asuntos Municipales"
"Jordan" 1893 "Diario de sesiones" La Plata Mayo
"Jordan" 1893 "Legislacion"
"Jordan" 1893 "Obras Públicas"
"Jordan" 1893 "Peticiones"
"Jordan" 1893 Julio intervencion Camara diputados sesion
"Jordan" 1893 comision diputados "Primera de"
"Jordan" 1893 diputados Lujan
"Jordan" 1893 licencia diputado
"Jordan" Collado escribanos ley 1891
"Jordan" Junio 1893 diputados
"Jordan" Lujan "1891" "Comisario"
"Jordan" Lujan ciudad 1893 proyecto
"Jordan" Lujan escribano 1886
"Jordan" Pilar comite 1893
"Jordan" barra Lujan concejo 1891
"Jordan" diputado 1892 Lujan "Diario de sesiones"
"Jordan" diputados provincia 1893 "Diario de sesiones"
"Jordan, Julio"
"Jordán" "Barón Demarchi"
"Jordán" "Quemú-Quemú" escribano
"Jordán" "ex-diputado" escribano
"Jordán, Julio"
"Josefa Cano" Jordan
"Juan M. Jordan" Lujan
"Julio Iordan"
"Julio Jordan" "Consejo Escolar"
"Julio Jordan" "La Verdad"
"Julio Jordan" "Union Civica"
"Julio Jordan" "Union Provincial"
"Julio Jordan" "Unión Cívica"
"Julio Jordan" "Unión Provincial"
"Julio Jordan" "comisionado municipal"
"Julio Jordan" "primera seccion"
"Julio Jordan" "primera sección"
"Julio Jordan" 1888 Lujan
"Julio Jordan" 1890 Lujan
"Julio Jordan" 1891
"Julio Jordan" 1892
"Julio Jordan" 1893
"Julio Jordan" 1894
"Julio Jordan" Battilana Casal
"Julio Jordan" Bocayuva
"Julio Jordan" Conesa escribano
"Julio Jordan" Costa
"Julio Jordan" Junin
"Julio Jordan" Lujan
"Julio Jordan" Luján
"Julio Jordan" Pilar
"Julio Jordan" barra Palacios
"Julio Jordan" diputado
"Julio Jordan" escribano
"Julio Jordan" intervención
"Julio Jordan" municipal Lujan
"Julio Jordan" registro
"Julio Jordan" senado provincia
"Julio Jordau"
"Julio Jordon"
"Julio Jordán"
"Julio Jordán" "Nombre del personal"
"Julio Jordán" "Quemú"
"Julio Jordán" "Quemú" escribano registro
"Julio Jordán" Junín escribano
"Julio Jordán" Neuquén
"Julio Jordán" Pampa escribano
"Julio Marcos Jordán"
"La Verdad" "Lujan" bisemanal 1896
"La Verdad" "Luján" "Año VI"
"La Verdad" "Septième année" Luján
"La Verdad" Lujan "Navarro Viola" 1896
"La Verdad" Lujan "imprenta" 1893 Orzali periódico
"La Verdad" Lujan Dollera
"La Verdad" Lujan Orzali
"La Verdad" Luján "Julio Jordan" imprenta
"La Verdad" Luján "Lugar de impresión"
"La Verdad" Luján "Seventh year"
"Lamela" "Julio Jordan"
"Lamela" Jordan cedulas hipoteca escribano
"Lujan y General Rodriguez" 1892 diputados proyecto Jordan
"Lujan, declarado recientemente Ciudad"
"Luján" "La Verdad" "Nombre del director"
"Mariano Palacios" "Edelmiro Palacios"
"Narciso Agüero" "primera seccion" diputados
"Narciso Agüero" Jordan diputados
"Perichon" "La Verdad"
"Presidente Municipal señor Pizarro"
"Primera de Hacienda" 1893 Jordan
"SR. JORDAN" "señor Presidente" 1891 Lujan
"SR. JORDAN" 1893
"SR. JORDAN" Lujan
"SR. JORDAN" diputados provincia
"SR. JORDAN" escribanos
"Sebastian Pizarro" "Tomas B. Pita" comision
"Sr. Jordan" "Pido la palabra"
"Sr. Jordan" diputado
"Trigésima segunda sesion ordinaria" 1891 escribanos
"Union Provincial" Pilar comité 1893
"carta firmada por J. Jordan"
"casa municipal" Jordan Lujan
"comisario de policia" Lujan 1891 Jordan
"comité del Pilar" "Union Provincial"
"contadores públicos" ley 1893 provincia Buenos Aires diputados
"decano de los escribanos" Jordan
"diputado Jordan"
"diputado Jordan" proyecto
"electos Diputados" "Narciso Agüero" 1891
"escribano Jordan"
"escribano" "Jordan" Lujan registro
"ex-diputado provincial" Jordan
"gremio de contadores" 1893
"optar al título de escribano" ley provincia 1891
"requisitos para optar al titulo de Escribano"
"se nombra" comision "Jordan" 1891 diputados
"señor Diputado Jordan"
"señor Jordan" "proyecto de ley" 1891
"señor Jordan" 1892 La Plata
"señor Jordan" Cámara provincia
"señor Jordan" comision diputados provincia
"señor Jordan" diputados 1891
"señores Diputados" "Jordan" proyecto 1892
"titulo de Escribano" Jordan 1891 proyecto
"titulo de escribano" examen "Códigos Civil" 1891 ley provincia Buenos Aires
```

## 4. Búsquedas web (buscador, hilo principal)
- `"Julio Jordan" diputado provincial Buenos Aires 1891`: 0 pertinente.
- `elecciones 29 de marzo de 1891 provincia de Buenos Aires diputados "primera sección"`: 0 directo; apareció el artículo de Barba y Mamblona (pr.2909), que trata 1908.
- `25 de julio de 1893 Legislatura provincia de Buenos Aires Costa revolución radical Cámara de Diputados disuelta`: bibliografía general, nada con la fecha.

Los asistentes de apoyo (Bloque B/C, Bloque E y barrido nominal) hicieron sus propias búsquedas en Google Books, Internet Archive y el *Boletín Oficial*. Sus hallazgos están citados en el informe con la fuente de origen.

## 5. Sitios probados y bloqueados
Ver el Informe, Anexo A.2. Accesibles: www.hcdiputados-ba.gov.ar (página `libros`: diarios desde 1946), normas.gba.gob.ar, archive.org (búsqueda y texto), memoria.fahce.unlp.edu.ar.

## 6. Segunda pasada (19/12/2026, tarde)
- `intranet.hcdiputados-ba.gov.ar/diarios/`: 1.068 URL candidatas (períodos 001-089, reuniones 0/1/2/3/5/10, prefijos `diario` y `A_diario`). Existen solo las del período 88 (1942). También se probaron nombres alternativos y los directorios `historico/`, `pdf/` y `documentos/` (403).
- `koha.senado-ba.gov.ar`: búsquedas «Jordan Julio», «diario de sesiones 1891», «diario de sesiones 1892», «diario de sesiones 1893» y «diario de sesiones camara de diputados 1893».
- `sedici.unlp.edu.ar`: buscador web con control anti-bots (418), no esquivado. OAI-PMH: `ListSets` y `ListRecords` de `com_10915_574`, `com_10915_661` y `col_10915_27483`; se filtró por 1891/1892/1893/Costa/Legislatura/Jordán/Luján/hipotecario/escribano/intervención.
- `www.memoria.fahce.unlp.edu.ar`: búsquedas «hechos revolucionarios de 1893», «Guillermo Udaondo Union Civica Nacional», «comandantes Guardia Nacional procesos electorales» y «Barba acuerdo politico 1891 Luis Saenz Peña» (esta última sin resultado). En los PDF bajados se buscó Jordán, Luján, Pilar, hipotecario, escribano, «25 de julio», Legislatura, Unión Provincial y Partido Provincial.
- `cdsa.aacademica.org`: redirige a `www.aacademica.org`, bloqueado.
- `digital.iai.spk-berlin.de`: búsqueda por RSS con `FULLTEXT:"Julio Jordan"` / `"Julio Jordán"`, bloqueada por control anti-bots (no esquivado). La OpenSearch solo da la plantilla y la OAI-PMH, metadatos.
- Internet Archive: *La Prensa* 3/7, 3/8, 14/8 y 27/8/1894 (causa del Banco Hipotecario).

## 7. Tercera pasada (19/12/2026, noche): Diarios de Sesiones desde Drive
- **Drive, carpeta «Diputados PBA»** (compartida por enlace por el Capitán). El conector de Drive rechazó los archivos de más de 10 MB y devolvió texto vacío. Se bajaron por `drive.usercontent.google.com` con el enlace público. Se encontraron tres PDF: el DS de 1891 (1.029 pp.) y dos escaneos del mismo tomo de 1892 (599 y 597 pp.). **El DS de 1893 no está.**
- **Extracción:** `pdftotext` en modo crudo y `-layout`; la capa de texto viene de Google Books.
- **Cadenas buscadas en los dos tomos:**
  - `Jord[aá]n`, con guiones de fin de línea unidos: 120 páginas en 1891 y 69 en 1892 (índices en `fuentes/ds_diputados/`);
  - `votacion nominal` y `verifica la votacion nominal`;
  - `Nolasco`, `escribanía del Banco Hipotecario`, `escribano del Banco` e `incompatib`;
  - `Harilaos` (65 apariciones en 1892, 0 en 1891);
  - `satisfech` y `minuta` (sesión del 7/7/1891);
  - `SESION … DE 18..` para fechar cada página.
- **Corrección de método:** el índice automático fechaba mal las páginas sin cabecera (por ejemplo, 26/8/1892 en lugar de 9/9/1892). Las fechas del informe se revisaron una por una contra la cabecera impresa.

## 8. Cuarta pasada (19/12/2026, noche): DS 1893
- **Drive:** listado de la carpeta con el conector (`parentId = …`). Apareció «Diario_de_Sesiones (3).pdf» (162 MB) y se bajó por `drive.usercontent.google.com`. Es el tomo `51E7AQAAMAAJ`, con 1.663 páginas: 1893 (pp. 1-248) y la Legislatura de 1894 (pp. 249-1663).
- **Cadenas:**
  - `Jord[aáà]n`: 40 apariciones (39 en 1893 y 1 en 1894, metafórica);
  - `Hermanas de los Pobres` y `contadores públicos` (pp. 1-248);
  - `afirmativa de 32`;
  - `primera seccion electoral` y `Apruébanse las elecciones` (1894);
  - nombres de los compañeros de sección en 1894.
- **Verificación:** la presencia del 25/7/1893 se comprobó en la columna de presentes de la página en modo `-layout`, no solo en el índice.
