# Brief del mapa ilustrado de Vastela

Para quien dibuje o genere el mapa. Canon de referencia: `../canon/mapa.md`. Guía de posiciones: `../canon/mapa-boceto.png`.

## 1. Entregables

**A. Mapa del juego (obligatorio).** Pixel art, 1280 × 800 px (dibujado a 640 × 400 y escalado ×2 sin suavizar). PNG.
**Sin ningún texto**: los nombres los pongo yo en el juego, con la tipografía de la interfaz, para poder traducirlos,
moverlos y marcar lugares descubiertos. Los generadores de imágenes además escriben mal las letras.

**B. Mapa de tela (opcional, para más adelante).** Versión ilustrada de alta resolución pensada para imprimir sobre tela
y venderla con una edición de lujo. En los 80's, algunos juegos de rol de computadora venían con un mapa de tela en la caja;
como Urdamar es una tela, ese objeto tiene sentido dentro del mundo.

## 2. Idea central

Vastela es un pedazo de tela visto desde arriba. Que se note en tres cosas:

1. **Los cuatro bordes son los bordes de una tela**:
   - **Oeste, el Orillo**: más allá del mar, una franja recta y luminosa de hilos apretados, con un dibujo tejido regular. Es el borde que no se deshace.
   - **Norte, el Dobladillo**: la tela se curva hacia arriba y vuelve por encima de la tierra. Se ve el pliegue enrollado y, encima,
     la cara de atrás de la tela colgando boca abajo: tierra con colores más oscuros e invertidos, que proyecta sombra sobre el norte.
   - **Este, el Borde**: la tierra termina en un corte irregular, con hilos cortados que cuelgan hacia un vacío gris sin reflejos ni textura.
   - **Sur, las Hilachas**: la costa se abre en islas cada vez más chicas, unidas por hebras; las últimas son solo hilos sueltos.
2. **La trama aparece en la textura**: el tramado de píxeles (dithering ordenado) del mar y de las llanuras puede imitar
   un tejido de urdimbre y trama. Sutil: se tiene que descubrir al mirar de cerca.
3. **Lo que hay en el mundo sale de la tela**: la cordillera central es un esqueleto; las cordilleras del sur son costuras rectas;
   un bosque parece terciopelo; una región es una marca de quemado.

## 3. Composición

- Horizontal. El continente ocupa el 75 % del ancho. Mar de Maren y Orillo a la izquierda (10 %), vacío gris a la derecha (12 %).
- El pliegue del norte ocupa la franja superior (15 % del alto); las Hilachas, la franja inferior.
- Respetar las posiciones del boceto (coordenadas x, y de 0 a 100 en `canon/mapa.md`). Las formas pueden cambiar; el orden de los lugares, no.
- Decoración de época, sin texto: marco de borde tejido con una lanzadera en cada esquina; arriba a la derecha, sobre el vacío,
  la **Luna Remendada** con su cicatriz plateada; abajo a la izquierda, una **rosa de los hilos** (un huso con cuatro hebras hacia los cuatro bordes) en lugar de rosa de los vientos.

## 4. Paleta

La paleta EGA de 16 colores, sin colores fuera de ella:

| Hex | Uso |
|---|---|
| `#000000` | Contornos, la Quemadura, sombras |
| `#0000AA` | Mar profundo |
| `#5555FF` | Mar costero, ríos, Lago de Ayer |
| `#55FFFF` | El Orillo, reflejos, hielo del Dobladillo |
| `#00AA00` | Tierra fértil |
| `#55FF55` | Pastos claros, brillos del bosque |
| `#00AAAA` | Las Hilachas, hebras entre islas |
| `#AA5500` | La Columna, caminos, tierra seca |
| `#FFFF55` | El Mediodía, la luna, luces de ciudades |
| `#FFFFFF` | Hueso de la Columna, costuras, escarcha |
| `#AAAAAA` | Tierras Raídas, niebla de Valdemora |
| `#555555` | El vacío del Mar sin Fondo, la cara colgante del pliegue |
| `#AA0000` | Islas Teñidas, vetas de fuego en la Quemadura |
| `#FF5555` | Mar teñido de las Islas Teñidas |
| `#AA00AA` | La Felpa (sombras moradas), Zurcidos |
| `#FF55FF` | Hilos sueltos de las Marañas y de la Orla |

## 5. Región por región

| Región | Qué tiene que verse | Qué evitar |
|---|---|---|
| El Dobladillo | Penumbra azulada bajo el pliegue; escarcha blanca; cascadas finas que suben hacia la cara colgante; la Bisagra en el punto donde el pliegue casi toca el suelo, con una escalera hacia arriba | Montañas nevadas genéricas |
| Islas Teñidas | Islas volcánicas negras en un mar rojo y dorado, como si sangrara; una silueta de cráneo divino semihundido | Dragones dibujados volando |
| Imperio de las Murallas | Campo dividido en cuadros perfectos por murallas; ríos canalizados en líneas rectas; Corvendal como siete anillos concéntricos | Castillos de cuento |
| Merced | Ciudad portuaria densa en la boca del río Hebra, con muchos barcos | |
| Lago de Ayer | Lago quieto con un cielo dibujado dentro que no coincide con el del mapa (otra hora, otra luna); torre en una isla | |
| La Columna | Espinazo visible de norte a sur: vértebras blancas, costillas que bajan hacia los valles, una cuenca de ojo vacía | Cordillera común marrón |
| El Tuétano | Bocas de mina en los huesos, luces amarillas dentro | |
| Valdemora | Valle cubierto de niebla gris, con un borde de puntadas mal hechas alrededor (es un zurcido); Castro Mora asomando | Murciélagos, lunas rojas |
| Tierras Raídas | Zona descolorida, trama de la tela visible como si estuviera gastada; ruinas que se repiten iguales | Desierto de arena |
| La Quemadura | Mancha negra con la forma de una plancha apoyada; vetas rojas de fuego lento; Brasaviva en el centro | Dunas, palmeras |
| El Mediodía | Campos amarillos ordenados en rayos que apuntan a Lumbre; catedral brillante | |
| La Felpa | Bosque de copas redondas y blandas, morado oscuro y verde, sin claros; textura de terciopelo | Árboles icono repetidos |
| Las Marañas | Lianas que bajan desde los hilos cortados del Borde y se enredan sobre ríos negros; una pirámide sin entrada | Selva genérica |
| Las Hilachas | Islas cada vez más finas, hebras celestes que las unen, las últimas islas hechas solo de hilo | |
| El Borde | Corte irregular, hilos colgando, pueblos de cuerdas (Colgadero) en el acantilado | Agua en el vacío |
| Las Puntadas | Cordillera recta del sur, como una costura con puntadas regulares | |

## 6. Estilo

- Pixel art de la época: sin antialiasing, sin degradados suaves, sin brillos ni desenfoques. Bordes duros. Contornos de costa de 1 píxel negro.
- Referencias de época: los mapas de los manuales y cajas de juegos de rol de computadora de mediados de los 80's,
  y los mapas impresos en tela que traían algunas de esas cajas.
- No usar textura de pergamino: el mapa es una tela, no un papel.
- Sin monstruos marinos ni ilustraciones decorativas genéricas de mapa fantástico.

## 7. Lista de control para aprobarlo

- [ ] 1280 × 800, PNG, solo colores de la paleta, sin texto ni firma.
- [ ] Los cuatro bordes se reconocen sin explicación.
- [ ] La Columna se lee como un esqueleto.
- [ ] Las 10 ciudades están en sus posiciones y se pueden marcar.
- [ ] Se nota la tela en la textura al mirar de cerca.

## 8. Instrucción para generadores de imágenes (en inglés, que funciona mejor)

Usar el boceto `mapa-boceto.png` como imagen de referencia de composición, si la herramienta lo permite.

> Top-down fantasy world map in 1980s EGA pixel art style, strict 16-color EGA palette, hard pixels, ordered dithering, no anti-aliasing,
> no text, no labels. The continent is a piece of woven cloth seen from above, subtle woven texture in the dithering. West edge: beyond the sea,
> a perfectly straight glowing band of tightly woven threads on the horizon. North edge: the land curls upward and folds back over itself,
> the underside of the cloth hangs upside down above the northern lands, darker inverted colors, casting shadow over a frosty twilight region,
> thin waterfalls flowing upward into the fold. East edge: the land ends in a ragged torn edge with cut threads hanging over an empty grey void
> with no reflections. South edge: the coast frays into smaller and smaller islands connected by thin cyan threads, the last islands made only of thread.
> A long north-south mountain range shaped like a giant's skeleton spine with white vertebrae and ribs. A perfectly straight seam-like mountain range
> across the south. A forest like dark purple velvet in the southwest. A black burn mark shaped like a clothing iron with red fire veins in the southeast-center.
> A grey colorless worn steppe in the east-center. A misty grey valley with badly stitched edges in the northeast. Volcanic black islands in a blood-red
> and gold sea in the northwest. Square fields divided by walls and straight canals in the west-center, a city of seven concentric rings.
> A still lake with a different sky reflected in it. A jungle of tangled thread-like vines in the southeast. Decorative woven border frame with a
> weaving shuttle in each corner, a patched moon with a silver scar in the top right corner over the void, a spindle with four threads as a compass rose
> in the bottom left. 16:10 aspect ratio.
