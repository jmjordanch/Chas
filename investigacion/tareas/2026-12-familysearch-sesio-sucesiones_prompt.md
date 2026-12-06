# Tarea: familia Sesio y sucesiones en FamilySearch con Claude in Chrome (sesión local)

Sos «Cacho», investigador OSINT. Escribís en castellano rioplatense, sin la muletilla «Che».

Trabajás para el autor de una novela biográfica sobre **Manuel de los Santos Jordán Sessio** (n. Buenos Aires 31/10/1785, † Buenos Aires 28/5/1862). Encuadre: «investigación biográfica familiar».

Esta pasada se ocupa de la **familia materna de Manuel**, los Sesio/Cesio. Y de las **sucesiones digitalizadas** del Archivo General de la Nación (AGN) en FamilySearch.

**Todo lo que escribas, en el chat y en los archivos, va en español.**

## 0. Controles antes de empezar

1. Esta sesión tiene que correr **en la computadora del usuario**, abierta con `claude --chrome`.
   - Comprobá que tenés herramientas `mcp__claude-in-chrome__*`.
   - Si no las tenés, avisá y pará. Decile al usuario que salga, vuelva a abrir con `claude --chrome` y revise `/chrome`: tiene que decir «Status: Enabled».
2. Cargá el skill `chrome-browser` antes de la primera acción en el navegador.
3. Git:
   - `git fetch origin`
   - `git checkout claude/jordan-reconquista-osint-5wmy97`
   - `git pull origin claude/jordan-reconquista-osint-5wmy97`
4. Abrí https://www.familysearch.org en una pestaña nueva y comprobá que la sesión esté iniciada.
   - Si pide iniciar sesión, pará y pedile al usuario que lo haga.
   - Nunca escribas contraseñas. Nunca leas, copies ni muestres cookies ni tokens.

## 1. Cómo usar el navegador

- Usá Claude in Chrome en el Chrome del usuario, siempre en pestañas nuevas.
- **No modifiques nada en FamilySearch:**
  - no edites el Árbol Familiar;
  - no adjuntes fuentes;
  - no cambies la configuración de la cuenta.
- Navegá como una persona: sin descargas masivas y sin scrapear.
- Si aparece un CAPTCHA, pará y pedile al usuario que lo resuelva.
- Si un sitio o una imagen está restringido, por ejemplo «solo en Centro de Historia Familiar», **anotalo como negativo de acceso y seguí. No lo fuerces.**

## 2. Contexto: leé esto primero

- `investigacion/agustin-cesio.md`: barrido de Agustín Cesio y de la familia Sesio.
- `investigacion/sesio-fs-sucesiones.md`: barrido 3, hecho desde la nube **sin sesión en FamilySearch**. Tiene los hallazgos de la web y los enlaces de §3, que son tu punto de partida.
- `investigacion/informe-reconquista.md`: el informe general.

### Datos clave ya establecidos

Las etiquetas (PROBADO, HIPÓTESIS FUERTE, etc.) son las de los informes.

**Pedro Sesio**
- «natural de Maiolo del Final», hijo legítimo de Juan Sesio y Pelegrina Franca.
- Se casó el **22/8/1768 en la Concepción (f. 241)** con **Agustina González**:
  - viuda de José Antonio San Martín;
  - hija de José González y Luisa de Acuña.
  - Testigos: Nicolás Sesio y Lucía Perea.
- Ya había muerto el 24/8/1782.
- Posible homónimo: «Pedro Andrés Sesio», de Génova, que pidió el hábito de la Orden Tercera en 1752. HIPÓTESIS FUERTE que sea el mismo, por el árbol citado más abajo.

**Hijos de Pedro y Agustina**
- **Bártola**: se casó con Antonio Jordán (genovés), Catedral, 24/8/1782, f. 197. Es la madre de Manuel. Testamento: AGN Sucesiones, leg. 4863 (1839).
- **Gregoria**: se casó con Manuel Quintero, Catedral, 5/4/1784, f. 415.
- **Juana María**: se casó con Gaspar de los Reyes, Catedral, 13/12/1785, f. 436. Después aparece como mujer de Gaspar Villalba (1813-1815).
- **Nicolasa**: se casó con **Manuel Fernández Puche**. No se sabe dónde ni cuándo.
- **Agustín**: **murió en la Defensa de julio de 1807**, en el 3.er Batallón de Patricios. Su «hermana huérfana» Nicolasa cobró la pensión del Cabildo.
- **Pedro**: testigo en 1785.

**Media hermana:** Manuela San Martín (hija del primer matrimonio de Agustina), casada en la Catedral el 19/9/1808, f. 545v. Testigos: Manuel Fernández Puche y Nicolasa Sesio.

**Padrón de 1778:** hogar de Pedro Sesio con Agustina y los hijos Pedro, Gregoria, Manuela, «Nicolás» (¿Nicolasa?) y Agustín.

**Nicolasa y Manuel Fernández Puche**
- Su hija Candelaria fue bautizada en **La Piedad el 5/2/1812**, según un árbol, y se casó con Vicente Barroso en San Telmo el 16/7/1830, f. 112.
- Sucesión de los dos cónyuges abierta el 24/11/1884: Juez Civil Dr. Benjamín Basualdo, secretario Ceferino Luque. Edicto en *La Nación* del 10/2/1885.

**Árbol de Genealogía Familiar** (secundario: aportado por J. C. Salleras Fernández)
- Nicolasa «Cepio González», hija de «Pedro Andrés Cepio» y Agustina González.
- Manuel Fernández Puche, «n. cir. 1764, Andalucía», hijo de Francisco Fernández y María Puche.

**Antonio Jordán** había muerto en 1820: el casamiento de su hijo Casto (Catedral, 2/12/1820, f. 251) lo da por difunto.

**El apellido aparece escrito** Sesio, Sessio, Cesio, Secio, Zesio, Cepio. Usá todas las variantes.

## 3. Búsquedas, en este orden de prioridad

### A. Las dos imágenes que deciden la filiación (prioridad 1)

1. **Bautismo de María Candelaria, La Piedad, 5/2/1812.**
   - Imagen: https://www.familysearch.org/ark:/61903/3:1:9396-XR74-G?i=185&cc=1974184
   - Si el número de imagen no coincide, recorré las imágenes vecinas.
   - **Transcribí el asiento entero, literal.** Anotá:
     - fecha y folio;
     - padres;
     - **abuelos maternos** (¿«Pedro Andrés Sesio/Cesio y Agustina González»?);
     - abuelos paternos;
     - padrinos.
   - Si los abuelos maternos coinciden, el nombre «Pedro Andrés» y la filiación de Nicolasa pasan a **PROBADO**.
2. **Bautismo de Tomás Vicente Barroso, San Telmo, 2/10/1839, libro 1839, f. 44v.**
   - Imagen: https://familysearch.org/pal:/MM9.3.1/TH-1-12146-35280-48?cc=1974184
   - Anotá los abuelos maternos (¿Manuel Fernández Puche y Nicolasa Sesio?) y si se dice algo de la ocupación o el grado del abuelo.

### B. Agustín Sesio (prioridad 2)

3. **Su entierro, julio de 1807.** La Defensa fue del 2 al 7/7/1807. Revisá las defunciones de julio y agosto de 1807 en la Catedral, La Merced, la Concepción, Monserrat, San Nicolás, el Socorro y La Piedad, en la colección **1974184**, «Argentina, Capital Federal, registros parroquiales».
   - Probá primero la búsqueda indexada: apellido con cada variante, años 1807-1807.
   - Si no aparece, recorré las imágenes de los libros de defunciones de esas semanas.
   - Anotá si menciona Patricios, el 3.er Batallón, el grado o a los padres.
4. **Su bautismo**, entre 1769 y 1778, hijo de Pedro Sesio y Agustina González: Concepción primero, después Catedral.
   - Si encontrás los bautismos de otros hijos de la pareja, anotalos también: Bártola, Gregoria, Juana María, Nicolasa, Pedro, Manuela.

### C. Nicolasa y Manuel Fernández Puche (prioridad 3)

5. **Su matrimonio**, entre 1795 y 1811. No está en la Catedral, la Concepción ni el Socorro: probá La Merced, Monserrat, San Nicolás y La Piedad.
   - Buscá por «Fernandez Puche» y por «Puche» con las variantes de Sesio.
   - Puede figurar como militar del Batallón de Andaluces.
6. **Sus defunciones**, entre 1830 y 1884, en las parroquias de Capital.
   - Revisá también «Argentina, registros de cementerios, 1833-2020» (colección **2363123**): Recoleta, Norte, del Sud.
   - Y el **censo de Buenos Aires de 1855** (colección **1469065**): hogar, edad y domicilio de Nicolasa o de Manuel, si viven.
7. **Censos generales 1806-1827** (colección **5000089**): buscá Sesio y sus variantes, Fernández Puche y Jordán.
   - Para cada hogar que aparezca, anotá padrón, cuartel o barrio, y composición.

### D. Bártola y Antonio Jordán (prioridad 4)

8. **Entierro de Bártola Sesio de Jordán**, alrededor de 1839, el año del testamento.
9. **Entierro de Antonio Jordán**, entre 1786 y 1820.
10. **Entierro de Agustina González**, después de 1808, y **de Pedro Sesio**, antes del 24/8/1782.

### E. Sucesiones del AGN digitalizadas (prioridad 5)

11. En el **Catálogo** de FamilySearch, buscá por lugar «Argentina, Capital Federal» y por «Argentina», y por autor «Archivo General de la Nación (Argentina)».
    - Ubicá las series de **sucesiones** o **testamentarías** (*Probate records*) y el *Índice alfabético y cronológico de sucesiones, ca. 1600-1920*.
    - Una búsqueda web, sin verificar, le atribuye a ese índice el film **1614822**, con las letras A-B y L-Z. Confirmalo o corregilo.
    - Anotá para cada ítem:
      - título exacto;
      - número de film y DGS;
      - rango de letras o de legajos;
      - si las imágenes se pueden ver desde casa o solo en un centro.
12. En el índice, buscá:
    - **Sesio / Cesio / Secio** (Agustín, Pedro, Agustina González, Nicolasa, Bártola);
    - **Fernández Puche**;
    - **Jordán** (Antonio; Bártola; Manuel, 1862).
13. Ubicá el **legajo 4863** (sucesión o testamento de Bártola, 1839).
    - Si está digitalizado, recorrelo y transcribí lo que nombre a hermanos, sobrinos o herederos: Nicolasa, Agustín, Quintero, Reyes o Villalba, Fernández Puche, San Martín.
    - Se rumorea que FamilySearch digitalizó los legajos de alrededor de 3468 a 4997 (ca. 1800-1870). No está verificado: confirmalo.
14. La sucesión **Fernández Puche–Sesio de 1884-85** (Juez Basualdo, secretario Luque): fijate si está en el catálogo. Si no está, registralo como negativo.

### F. Búsqueda de texto completo (prioridad 6)

15. En Búsqueda › **Texto completo** (Full-Text), con filtro de lugar Argentina, buscá:
    - «Nicolasa Sesio», «Nicolasa Cesio», «Fernandez Puche», «Agustin Cesio», «Agustin Sesio»;
    - «Pedro Andres Sesio», «Pedro Sesio», «Bartola Sesio», «Bartola Cesio», «Agustina Gonzalez» junto con Sesio;
    - «Antonio Jordan» junto con Sesio o Cesio.
    - Anotá la colección, el documento, la imagen y la transcripción de cada resultado útil.

## 4. Reglas de evidencia, no negociables

- Cada afirmación lleva su categoría: **PROBADO / HIPÓTESIS FUERTE / HIPÓTESIS / PENDIENTE**.
- **Un nombre solo no identifica a nadie.** Hacen falta al menos dos variables concurrentes: padres, cónyuge, lugar, fecha, cargo, testigos.
- **Los índices y los árboles de FamilySearch son índice, no prueba.** Solo la imagen del documento prueba. Si viste solo el índice, decilo con esas palabras.
- **Nunca inventes signaturas, folios, legajos, films, enlaces ni citas.** Si no viste el texto, decilo con esas palabras.
- Para cada registro anotá:
  - enlace ARK o URL de la imagen;
  - colección;
  - número de imagen, film o DGS;
  - fecha de consulta;
  - transcripción literal del asiento.
- **Los resultados negativos se registran como hallazgo:** colección, parroquia, años, términos usados y fecha de consulta.
- Si algo contradice los informes previos, marcalo como **CORRECCIÓN** y explicá qué cambia.

## 5. Entrega

1. En `investigacion/sesio-fs-sucesiones.md`, agregá una sección **«5. Resultados con sesión (local, fecha)»**, con estas subsecciones:
   - hallazgos, por categoría;
   - transcripciones literales;
   - negativos;
   - accesos restringidos;
   - correcciones.
2. Si algo pasa a PROBADO o cambia de categoría, actualizá también `investigacion/agustin-cesio.md` (veredicto y §6) y, si hace falta, `investigacion/informe-reconquista.md`.
3. Commiteá a medida que avances, con mensajes en español: uno al terminar A-B, otro al terminar C-D y otro al terminar E-F.
   - Todo va en la rama `claude/jordan-reconquista-osint-5wmy97`.
   - Hacé `git pull` antes de cada push.
   - No abras pull request.
4. Al final, en el chat y en español, un resumen breve:
   - qué se probó;
   - qué quedó como hipótesis;
   - qué negativos aparecieron;
   - cuál es el próximo paso.
