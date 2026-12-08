# Dirección de arte: neo ochentas de fantasía

Decisión del autor (8/12/2026): estética moderna, neo ochentas, en la línea del synthwave y el outrun
(la identidad visual de Kavinsky como referencia de clima), aplicada a fantasía oscura de espada y brujería.
Nada de pixel art. Reemplaza toda indicación anterior de pixel art o paleta EGA.

## 1. Retro, no futurista (corrección del autor, 8/12/2026)

El primer intento de mapa (`referencias/mapa-intento-01.png`) salió con estética de ciencia ficción: grilla tipo Tron,
caminos que brillan como un circuito, cromo y marcos de neón. El autor lo rechazó por futurista.

Lo neo ochentas de Urdamar sale del **cine y las tapas de fantasía de los 80's** (las películas de espada y brujería, los cuentos de hadas
oscuros, las novelas de bolsillo con tapa pintada a aerógrafo), pintados con la **paleta y la luz del synthwave**: atardeceres magenta,
violeta y naranja, noches índigo, brillos de magia, grano de película. Lo que se toma del synthwave es el color y el clima, no la tecnología.

- **Sí**: atardeceres rayados, cielos magenta y violeta, contraluces, niebla iluminada, brillo mágico, grano de película, pintura a aerógrafo.
- **No**: grillas, circuitos, líneas que brillan como cables o redes, hologramas, cromo tecnológico, marcos de neón, interfaces.
- **La magia brilla como fuego, luna o bioluminiscencia**, no como un tubo de neón. Las hebras del mundo se ven como hilos de luz cálida o fría, finos y orgánicos.
- **La grilla de la tela** solo aparece en escenas mágicas puntuales (un conjuro que revela la tela, el Telar de los dioses), nunca en mapas ni paisajes comunes.
- **El cromo** queda solo para el logo del juego.

## 2. Principios

1. Fondo oscuro siempre (noche, penumbra, vacío). La luz viene del atardecer, la luna, el fuego y la magia.
2. Pintura digital con acabado de aerógrafo de los 80's: degradados suaves en cielos y metal, contornos limpios, contraste alto.
   Clima de tapa de novela de fantasía o de afiche de película de los 80's, con iluminación de neón.
3. Grano de película o de VHS sutil, aberración cromática leve en los bordes. Nunca tanto que moleste la lectura.
4. Composiciones de afiche: una figura o un lugar fuerte en el centro, horizonte bajo, cielo grande.
5. Lo de fantasía manda sobre lo retro: castillos, dragones, magos y armaduras, no autos, palmeras ni computadoras.
   El retro está en la luz, el color, la tipografía y el grano.

## 3. Paleta base

| Color | Hex | Uso |
|---|---|---|
| Noche profunda | `#0B0221` | Fondo general de la interfaz y de las imágenes |
| Índigo | `#1A0B3D` | Cielos nocturnos, sombras |
| Violeta | `#6B2FBF` | Magia arcana, montañas lejanas |
| Magenta neón | `#FF2E97` | Hebras, acentos, peligro |
| Rosa caliente | `#FF6AD5` | Brillos, atardeceres, la Orla |
| Cian neón | `#00F0FF` | Grilla de la tela, interfaz, el Orillo |
| Azul eléctrico | `#2D6BFF` | Agua, hielo, Oneira |
| Naranja atardecer | `#FF7A18` | Soles, fuego, la Quemadura |
| Amarillo sol | `#FFD319` | Sol rayado, oro, Auren |
| Rojo sangre | `#E0004D` | Sangre, villanos, Azhurak |
| Cromo claro / oscuro | `#E6E9F0` / `#8A93A6` | Títulos, metal, lo divino |
| Hueso | `#F2EDE4` | Texto principal sobre fondo oscuro |

## 4. Paleta por campaña o región

Cada campaña tiene su variante, para que se reconozca al primer vistazo.

| Campaña o región | Dominantes | Clima |
|---|---|---|
| Horror gótico (Valdemora) | Violeta, rojo sangre, gris niebla | Darksynth: neón que parpadea dentro de la niebla |
| Megadungeon del mago loco | Magenta, cian, verde ácido | Laberinto de luz que se reorganiza |
| Intriga urbana (Merced) | Rosa, cian, dorado | Noche de ciudad, faroles de neón, lluvia |
| Invierno eterno (Dobladillo) | Azul eléctrico, blanco, violeta | Aurora de neón bajo el pliegue |
| Carnaval feérico (Hilachas) | Rosa caliente, lavanda, celeste | Pasteles brillantes, cercano al vaporwave |
| El Tuétano | Naranja, ámbar, hueso | Forjas y médula luminosa |
| La Quemadura | Negro, naranja, rojo | Vidrio negro con vetas incandescentes |
| La Felpa | Verde profundo, morado, cian tenue | Silencio, bioluminiscencia |

## 5. Tipos de imagen y tamaños

| Tipo | Código | Tamaño | Notas |
|---|---|---|---|
| Paisaje | `pai` | 1920 × 1080 | Horizonte bajo, cielo grande; ilustra regiones y viajes |
| Castillo o edificio | `cas` | 1920 × 1080 | Silueta fuerte a contraluz |
| Escena | `esc` | 1920 × 1080 | Momentos clave de la historia |
| Retrato de PNJ | `pnj` | 1024 × 1280 | Plano medio, luz de neón lateral de dos colores (magenta de un lado, cian del otro) |
| Enemigo | `ene` | 1024 × 1280 | Cuerpo entero o plano medio, amenazante, fondo oscuro |
| Objeto | `obj` | 1024 × 1024 | Sobre fondo negro, brillo de neón |
| Trofeo | `tro` | 512 × 512 | Ícono-insignia, estilo parche o emblema cromado |
| Mapa | — | 2560 × 1600 | Ver `brief-mapa.md` |

Formato PNG o WebP de alta calidad. Sin texto dentro de las imágenes: los textos los pone el juego.

## 6. Tipografía e interfaz

- **Título del juego**: letras cromadas con reflejo de horizonte, más una palabra en caligrafía de neón (al estilo de los afiches de los 80's).
  Se diseña cuando se cierre el nombre (CP6).
- **Texto de lectura**: una tipografía limpia y legible, color hueso sobre noche profunda. La lectura larga manda: nada de neón en los párrafos.
- **Interfaz**: paneles oscuros con bordes finos de color cálido, botones que se iluminan suavemente al pasar el cursor, transiciones con
  barrido de VHS breve, líneas de escaneo opcionales (se pueden apagar).
- **Música** (para más adelante): una banda sonora synthwave y darksynth es parte de la identidad; conviene un compositor del género.

## 7. Qué evitar

- Todo lo que parezca ciencia ficción: grillas, circuitos, redes de líneas luminosas, cromo tecnológico, hologramas, marcos de neón.
- Palmeras, autos, computadoras, delfines, bustos griegos: son los lugares comunes del synthwave y no pertenecen a Urdamar.
- Neón en todo: si todo brilla, nada brilla. El neón marca magia, hebras, peligro y lo importante de cada imagen.
- Fantasía genérica de videojuego moderno sin el sello de los 80's.
- Nombres de artistas vivos en las instrucciones para generadores de imágenes: por respeto y para no tener problemas al vender.

## 8. Instrucción base para generadores de imágenes

Plantilla en inglés (funciona mejor); reemplazar lo que está entre corchetes:

> [subject], 1980s dark fantasy film poster, airbrushed 1980s fantasy paperback cover painting, synthwave sunset color palette
> (magenta, violet, deep indigo, warm orange), dramatic backlight, magical glow like moonlight and firelight, atmospheric mist, film grain,
> hand-painted, cinematic composition, no text, no lettering, no watermark

Negativo: `futuristic, sci-fi, cyberpunk, neon grid, circuit board, glowing network lines, hologram, chrome, technology, digital interface, Tron, text, watermark`

Para que todas las imágenes se vean de la misma familia: usar siempre la misma herramienta y, si la permite, una imagen de referencia de estilo
(la primera que apruebes se convierte en la referencia de todas las demás).

## 9. Imagen de referencia de estilo

**Referencia 1 (aprobada como base, 8/12/2026)**: `../campanas/gotica/img/gotica-pnj-01.jpg`, retrato de Ilario Vant.
Lo que fija: pintura de tapa de fantasía de los 80's, cielo rojo y violeta, luna con cicatriz cosida, niebla, contraluz, nada futurista.
Para las imágenes siguientes: adjuntarla como referencia de estilo en el generador.
Versión 2 (retocada): expresión de duelo y hombreras austeras, corregidas. Primera versión en `../referencias/ilario-intento-01.jpg`.
Retoques pendientes: la arena del reloj debe caer hacia arriba (se puede resolver invirtiendo el interior del reloj en un editor);
el anillo debe verse cosido con hilo de plata.
