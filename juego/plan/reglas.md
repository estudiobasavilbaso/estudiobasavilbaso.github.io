# Reglas de trabajo del juego

Estas reglas mandan sobre cualquier sesión. Si una sesión nueva retoma el trabajo, lee primero
`ESTADO.md`, después este archivo y después solo los archivos de canon que necesite la tarea.

## 1. Decisiones cerradas (8/12/2026)

1. Modelo: librojuego ampliado, todo escrito, sin IA dentro del juego. Muchos finales distintos por campaña.
2. Reglas: base SRD 5.2 (CC-BY-4.0) con mucha más variedad propia de especies y subclases.
3. Idioma: español rioplatense neutro de narración (tercera o segunda persona según la escena; nada de "vosotros").
   Inglés más adelante, como traducción de texto terminado.
4. Estética: neo ochentas (`diseno/direccion-de-arte.md`); nada de pixel art.
5. Tono: mixto, cambia con cada aventura (horror, comedia, épica, intriga).
6. Señas de identidad, en este orden: villanos, profundidad psicológica, decisiones difíciles con
   sacrificios necesarios, puzzles, complejidad social, mundo elaborado (facciones, naciones, dioses, planos, semiplanos).

## 2. Canon

- El canon vive en `canon/`. `canon/INDICE.md` lista cada archivo y lo que contiene.
- Antes de inventar un nombre, lugar, dios o hecho histórico, buscarlo en `canon/glosario.md` y en `canon/` (grep). Nada se contradice.
- Todo nombre propio nuevo se agrega al glosario en la misma sesión. Al cerrar cada fase, regenerar el libro compilado.
- Todo hecho nuevo que una campaña establezca y que afecte al mundo se registra en el archivo de canon que corresponda.
- Las verdades del mundo tienen niveles (ver `canon/00-urdamar.md`): ninguna campaña revela un nivel
  más alto que el que le toca según el plan.

## 3. Propiedad intelectual

- Del SRD 5.2 se usan reglas, clases, la subclase SRD de cada clase, especies, conjuros y monstruos que figuran en él,
  con la atribución CC-BY en los créditos.
- Prohibido usar nombres, personajes, lugares, dioses o textos de ambientaciones y aventuras oficiales
  (por ejemplo: Strahd, Barovia, Halaster, Undermountain, Vecna, Tiamat, Lolth, Faerûn, Greyhawk, Eberron, Ravenloft)
  o de otras obras. Las campañas exploran géneros, no copian aventuras.
- Términos genéricos de mitología y fantasía (dragón, lich, vampiro, gigante, diablo) se pueden usar.

## 4. Estilo de escritura

- Prosa sin tics de IA (skill `escritura-sin-tics-de-ia`): el detalle raro y preciso antes que el adjetivo,
  los personajes actúan en vez de explicar lo que sienten, cada PNJ habla distinto.
- Texto de escena: entre 60 y 220 palabras. Las escenas clave pueden llegar a 400.
- Las opciones se escriben como acciones del personaje, cortas, en primera persona o infinitivo, sin revelar el resultado.
- No usar "tapiz" como metáfora ni "urdir" en sentido figurado de forma repetida: el telar del mundo es literal.

## 5. Diseño de campañas

Cada campaña cumple con todo esto antes de darse por terminada:

- Villano según `diseno/villanos.md` (ficha completa, voz probada, plan con contingencias, reloj).
- Al menos 3 dilemas sin opción limpia; cada sacrificio tiene consecuencia visible en el epílogo.
- Al menos 5 puzzles de tipos distintos (de nudos, lógica, acertijo, deducción social, entorno),
  resolubles razonando; una tirada puede dar una pista con costo, nunca la solución gratis.
- Al menos 4 PNJ con ficha psicológica (deseo, miedo, herida, valor, secreto, cómo cambian según la relación).
- Rutas exclusivas por clase, especie, dios o trasfondo en todos los actos.
- 3 actos; separaciones reales al final de los actos 2 y 3; epílogos combinatorios.
- Archivo `imagenes.md` con la lista de imágenes, y el verificador sin errores.

## 6. Convenciones técnicas

- Escenas en Ink, un archivo por acto: `campanas/<codigo>/acto1.ink`.
- Variables: `rep_<faccion>`, `fav_<dios>`, `rel_<pnj>_<eje>` (eje: conf, miedo, deseo, rencor), `vil_<villano>_<dato>`,
  `sec_<secreto>` (booleana), `reloj_<amenaza>`.
- Imágenes: `<campaña>-<tipo>-<nn>.png`; tipos: pai (paisaje), cas (castillo o edificio), ene (enemigo),
  pnj, obj (objeto), esc (escena). Ejemplo: `gotica-pnj-03.png`.

## 7. Ahorro de tokens

- No releer archivos cerrados salvo para verificar un dato puntual (grep antes que leer entero).
- Datos repetitivos en JSON compacto; prosa solo donde el jugador la va a leer.
- Al cerrar cada sesión: actualizar `ESTADO.md` (hecho, siguiente, pendientes del autor) y hacer commit.
