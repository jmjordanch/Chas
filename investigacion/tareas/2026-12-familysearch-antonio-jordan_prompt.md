# Tarea: barrido completo de FamilySearch sobre Antonio Jordán y la familia (1778-1820), con Claude in Chrome (sesión local)

Trabajás en castellano rioplatense para el Dr. Juan Manuel Jordán Chelini («Capitán»; nunca lo trates de «Che»). Sos investigador histórico experto en fuentes del Buenos Aires virreinal y revolucionario. El tema es el Capítulo 2, «Los años oscuros» (1785-1817), de la biografía de **Manuel de los Santos Jordán Sessio** (n. Buenos Aires 31/10/1785, † 28/5/1862).

## 0. Controles antes de empezar
1. Esta sesión tiene que correr **en la computadora del Capitán**, abierta con `claude --chrome`, o en la app Claude Desktop con Claude in Chrome activo.
   - Comprobá que tenés herramientas `mcp__claude-in-chrome__*`.
   - Si no las tenés, avisá y pará.
2. Cargá el skill `chrome-browser` antes de la primera acción en el navegador.
3. Git:
   - `git fetch origin`
   - `git checkout claude/manuel-jordan-sessio-biography-do4afc`
   - `git pull origin claude/manuel-jordan-sessio-biography-do4afc`
4. Abrí https://www.familysearch.org en una pestaña nueva y comprobá que la sesión esté iniciada.
   - Si pide iniciar sesión, pará y pedile al Capitán que lo haga.
   - **Nunca escribas contraseñas.**
   - Si aparece un CAPTCHA, pará y pedí que lo resuelva él.
5. Navegá como una persona: sin descargas masivas y sin tocar la configuración de la cuenta.

## Contexto que tenés que leer primero
- `investigacion/capitulo-2-anios-oscuros.md`: lo hallado el 5/12/2026, las correcciones y los negativos.
- `investigacion/2026-11-familysearch-oldnews.md`: las colecciones de FamilySearch ya descritas.

**Datos firmes**
- Antonio Jordán: genovés, comerciante, analfabeto (firma «a ruego»). Casado en Buenos Aires en 1782 con **Bártola Sessio**, quien testó el 8/11/1839 (AGN, Sucesiones, leg. 4863). Antonio **quebró entre 1789 y 1791**.
- Manuel de los Santos: bautizado en **La Merced** el 31/10/1785. Padrinos: Pedro Espejo y María Sessio.
- Hermanos: Pedro Ángel, Juan Cornelio, Joseph Antonio, Manuel Gaspar de la Trinidad (párvulos) y Casto José (n. 1795, † entre 1833 y 1839; su viuda fue Ysabel Areco).
- Antonio **no figura** en los padrones de extranjeros de 1804, 1807 y 1809. Hipótesis: murió entre 1795 y 1804.
- Primera unión de Manuel: con **Manuela Meza (Mesa) y Benítez**. Hijos: Ciriaca (~1819) y Juan Manuel I, bautizado en Montserrat el 7/5/1820.
- Posibles parientes de Bártola en el padrón de 1778: Nicolás Sesio (hijos Juan Vicente y Josefa) y Pedro Sesio (mujer Agustina).
- Un **Ramón Luciano Jordán** fue portero de la Contaduría de Propios en 1790. Parentesco desconocido.

**Variantes de apellido para todas las búsquedas:** Jordan, Jordán, Jordá, Giordano, Jordano, Xordan, Iordan; Sessio, Sesio, Cesio, Secio, Sezio, Sesso.

**Homónimos: trampa.**
- Manuel Jordán de Cochabamba (Resguardo 1799, alférez 1803, capitán 1811).
- Manuel Jordán Valdivieso, chileno: alférez de la Escolta Directorial de Chile en 1819.
- Manuel Jordán Tristán, de Valladolid.
- Francisco Jordán, cordobés.
- Juan Bautista Jordán, de Cádiz: frente aparte, no mezclar.

## 1. Objetivos, en orden de prioridad
1. **El concurso o quiebra de Antonio Jordán (1789-1791)**: expediente, acreedores, inventario, domicilio, fiadores.
2. **Muerte y sucesión de Antonio** (ventana 1795-1810): partida de defunción, testamento, inventario, división de bienes.
3. **Otros actos legales**: poderes, fianzas, ventas, deudas, pleitos de Antonio Jordán o de Bártola Sessio, 1782-1820.
4. **La primera firma autógrafa de Manuel**, en cualquier acto de 1800-1820.
5. **Casamiento de Manuel con Manuela Meza** (ventana 1812-1819).
6. Manuel como **padrino o testigo**, 1800-1820.

## 2. Búsquedas, en orden

### A. Búsqueda de texto completo (Full-Text Search)
Está en https://www.familysearch.org/search/full-text (Labs). Filtros: **Lugar = Argentina**; años 1780-1820.
- Corré cada una por separado: `"Antonio Jordan"`, `"Antonio Jordán"`, `"Jordan" concurso`, `"Jordan" acreedores`, `"Bartola Sessio"`, `"Bartola Sesio"`, `"Bartola Cesio"`, `"Barthola"` con Jordan, `"Manuel Jordan"`, `"Manuel de los Santos Jordan"`, `"Casto Jordan"`, `"Manuela Meza"` o `"Manuela Mesa"` con Jordan.
- Para cada resultado anotá:
  - título de la colección y del film o grupo de imágenes (DGS);
  - número de imagen;
  - la URL o el ARK de la imagen;
  - la **transcripción literal** del pasaje, leída **en la imagen**, no solo en el texto automático.
- Si el filtro «Argentina» no da resultados, repetí sin filtro de lugar con los mismos términos y filtrá a mano.

### B. Catálogo de FamilySearch (https://www.familysearch.org/search/catalog)
Buscá por lugar: «Argentina, Capital Federal, Buenos Aires» y «Argentina, Buenos Aires». Revisá estos temas:
- Notarial records / Registros notariales / Protocolos.
- Court records / Probate records / Sucesiones / Testamentarías.
- Bankruptcy / Concursos; Tribunal del Consulado.
- Military records (ya conocidos: films **007977487**, «Registros militares 1787-1809»; **1840686**, ítem 3; **1840689**, hojas de servicio I-Z).
- Church records de **La Merced**, **Montserrat**, **Catedral** (las dos series de matrimonios), **San Nicolás**, **Concepción** y **Socorro**.

Para cada serie útil anotá el título exacto, el autor o archivo (por ejemplo, AGN), los años, el número de DGS o de film y si las imágenes son visibles desde casa. Después recorré las imágenes con prioridad en:
1. índices de otorgantes de los protocolos, 1789-1810, letras J y S;
2. índices de concursos o sucesiones, letra J;
3. las revistas de Patricios de 1806-1809 (film 007977487, imágenes ~400-642).

### C. Registros indexados (Records)
- **Defunción de Antonio Jordán**, adulto, Buenos Aires, 1795-1810. Si las parroquias tienen imágenes navegables pero sin índice, revisá a mano en este orden: La Merced, Montserrat, Catedral.
- **Defunciones de párvulos Jordán** (los hermanos de Manuel), 1783-1800.
- **Matrimonio de Manuel Jordán con Manuela Meza o Mesa**, 1810-1820.
- **Bautismo de Ciriaca Jordán**, ~1818-1820.
- **Bautismo y matrimonio de Ramón Luciano Jordán.**
- **Casamiento de Antonio Jordán con Bártola Sessio** (1782): ver la imagen y transcribir los padres de Bártola y los testigos.

## 3. Reglas probatorias, innegociables
- Cada afirmación lleva estado: **PROBADO / HIPÓTESIS FUERTE / HIPÓTESIS / PENDIENTE**.
- El nombre solo nunca identifica. Valen la filiación (hijo de Antonio y Bártola), la edad, la naturaleza, el domicilio, la firma o los parientes presentes en el mismo acto.
- **Las fechas salen del documento, nunca del metadato** de FamilySearch.
- Los árboles colaborativos de FamilySearch son índice, jamás prueba.
- Lo negativo se registra como hallazgo: qué búsqueda, en qué colección o film, con qué términos y en qué fecha.
- No inventes signaturas, folios, ARK ni citas. Si no viste la imagen, decilo.
- Todo «Manuel Jordán» sin filiación va a la lista de «sin identificar».

## 4. Entrega
- Archivo nuevo: `investigacion/2026-12-familysearch-antonio-jordan.md`, con estas secciones:
  1. hallazgos por objetivo (§1), con estado y transcripción;
  2. series de FamilySearch identificadas (título, DGS o film, años, acceso);
  3. negativos;
  4. «sin identificar»;
  5. correcciones a `capitulo-2-anios-oscuros.md`, marcadas **CORRECCIÓN**;
  6. qué queda para la sala del AGN.
- Si algún hallazgo responde una de las siete preguntas del Capítulo 2, actualizá también `capitulo-2-anios-oscuros.md` (§1 cronología, §3 respuestas).
- Commiteá a medida que avances (uno por cada bloque A, B y C) en la rama `claude/manuel-jordan-sessio-biography-do4afc`, con `git pull` antes de cada push.
- Al final, un resumen breve en el chat.
