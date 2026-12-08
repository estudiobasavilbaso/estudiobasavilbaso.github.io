# PLAN MAESTRO — Juego de rol de texto (mundo propio, estilo 80's, reglas 5.5e)

> Nombre de trabajo del proyecto: **"PROYECTO GRIMORIO"** (provisorio, se elige en la sesión 2).
> Fecha del plan: 8/12/2026. Duración prevista: **50 sesiones de trabajo**, con 6 checkpoints.

---

## 1. Qué vamos a construir

Un juego de rol de texto, jugable en el navegador, con estética de computadora de los 80's
(pantalla de fósforo o paleta EGA de 16 colores, ilustraciones pixel art, tipografía de terminal),
ambientado en un mundo original con:

- **Panteón** de 20 a 30 deidades con agendas propias, rivalidades, dogmas y herejías.
- **Mapa** de un continente principal más regiones periféricas, planos y un inframundo.
- **8 a 12 naciones** con política interna, economía, ejércitos, religión oficial y secretos.
- **Conflictos** entre naciones, entre dioses y cruzados (naciones usadas por dioses, dioses usados por naciones).
- **Intrigas**: facciones, sociedades secretas, conspiraciones con relojes que avanzan aunque el jugador no mire.
- **Interacción social profunda**: cada personaje no jugador (PNJ) importante tiene un modelo psicológico
  (rasgos, necesidades, miedos, valores, heridas, memoria de lo que el jugador hizo, creencias sobre el jugador).
- **Creatividad**: el jugador puede escribir lo que quiere hacer, no solo elegir de un menú.
- **Reglas**: creación de personaje, tiradas, combate y conjuros con reglas compatibles con la 5.5e.
- **Inicios de campaña** múltiples y **campañas largas** (ver punto 5).

## 2. La decisión de diseño más importante: cómo se genera el árbol de posibilidades

Un árbol "muy muy muy grande" escrito a mano es imposible de terminar: cada decisión multiplica las ramas.
Hay tres caminos:

| Modelo | Cómo funciona | Tamaño del árbol | Costo por jugador | Riesgo |
|---|---|---|---|---|
| **A. Árbol escrito** (estilo librojuego) | Todo el texto está escrito; el jugador elige opciones | Finito (miles de nodos) | Cero | Menos libertad; mucho texto |
| **B. Narrador IA libre** | Un modelo de lenguaje improvisa todo | Infinito | Alto | Pierde coherencia, inventa reglas, "se nota la IA" |
| **C. Híbrido (recomendado)** | El código simula el mundo y las reglas; los hitos se escriben a mano; la IA narra y resuelve lo imprevisto dentro de límites | Prácticamente infinito, con columna vertebral escrita | Medio (se puede bajar con caché y modelos chicos) | Requiere ingeniería cuidadosa |

**Recomendación: C.** El motor (código) decide las tiradas, el estado del mundo, la reputación, el favor
de los dioses y la psicología de los PNJ. La IA solo convierte ese estado en prosa y entiende lo que el
jugador escribe. La IA nunca decide si un ataque acierta ni contradice la biblia del mundo: se le pasa
el canon relevante en cada escena. Así el árbol es enorme pero coherente.

El modelo A queda igual como base: todos los hitos, finales, escenas clave y diálogos centrales se escriben.
Si más adelante se quiere una versión sin IA (más barata, offline, para consolas), sale de ese material.

## 3. Realidad legal para poder venderlo (importante)

1. **Reglas y contenido comercializable**: Wizards of the Coast publicó el **SRD 5.2** (reglas 2024, la "5.5e")
   con licencia **Creative Commons CC-BY-4.0**. Eso permite usar y vender sus reglas con la atribución que exige.
   Incluye las 12 clases, pero **solo una subclase por clase**, 9 especies y una parte de los conjuros,
   monstruos y trasfondos. Lo que no está en el SRD (resto de subclases, especies de otros libros,
   *Unearthed Arcana*, material de suplementos) **no se puede incluir en un producto comercial**.
   - Solución: usar todo el SRD 5.2 y **diseñar subclases, especies y conjuros propios** que llenen los huecos
     (es más trabajo, pero el resultado pasa a ser propiedad tuya y diferencia el producto).
2. **Marcas**: no se puede usar "Dungeons & Dragons", "D&D" ni logos en el nombre ni en la promoción.
   Sí se puede decir, con la fórmula de atribución del SRD, que el juego usa material del SRD 5.2.
3. **Aventuras oficiales** (Strahd, el dungeon del mago loco, etc.): sus personajes, lugares, mapas y textos
   no son de uso libre. **No se pueden integrar.** Lo que sí se puede hacer, y es mejor para vender,
   es crear **campañas originales que exploren los mismos géneros** (horror gótico, megadungeon, etc.)
   con personajes, lugares, tramas y nombres propios. Ver punto 5.
4. **Imágenes**: las que me mandes deben ser tuyas o con licencia comercial, y originales
   (no copias de ilustraciones de TSR/Wizards ni de artistas reconocibles).
5. Antes de lanzar conviene una revisión con un abogado de propiedad intelectual (marca del juego,
   atribución CC-BY, términos de uso y política de datos si hay IA).

## 4. Arquitectura técnica (propuesta)

- **Contenido** separado del código: biblia del mundo en Markdown (para leer) y datos en JSON
  (dioses, naciones, PNJ, lugares, objetos, escenas). Un único archivo índice para no releer todo cada sesión.
- **Motor** en JavaScript/TypeScript, corre en el navegador: reglas SRD, simulación de facciones y dioses
  ("reloj del mundo"), modelo psicológico de PNJ, memoria y reputación, guardado de partidas.
- **Narrador IA** opcional, detrás de un servidor propio (para no exponer claves), con presupuesto de
  tokens por escena y caché del canon.
- **Interfaz 80's**: pantalla de texto con efecto CRT, paleta EGA, retratos e ilustraciones pixel art,
  mapa navegable, hoja de personaje estilo ficha impresa.
- **Repositorio propio y privado** para el juego (este repo es la web del estudio y no conviene mezclarlo).

## 5. Contenido

### 5.1 Inicios de campaña (10)
Distintos puntos de entrada según origen, clase y región: prisionero de guerra, novicio de un templo
que pierde a su dios, heredero exiliado, tripulante de un barco naufragado, aprendiz de un mago que
desapareció, soldado desertor, espía de una corte, peregrino, mercenario contratado por una herejía,
superviviente de una aldea arrasada. Cada inicio engancha con 2 o 3 campañas largas.

### 5.2 Campañas inspiradas en los grandes géneros de las aventuras clásicas (originales)
Cada una explora un género que las aventuras oficiales hicieron famoso, con contenido 100 % propio:

| # | Género (inspiración) | Campaña original |
|---|---|---|
| 1 | Horror gótico en un dominio maldito con un señor inmortal | Valle encerrado en niebla, señor vampírico con historia trágica propia |
| 2 | Megadungeon de un archimago loco | Torre-abismo de 20+ niveles que cambia, con un creador enloquecido |
| 3 | Aventura inicial en la frontera (mina perdida) | Pueblo minero, forja ancestral, banda de saqueadores |
| 4 | Culto de dragones que invoca a una reina dragón | Culto que quiere despertar a una deidad dracónica de este panteón |
| 5 | Escape del inframundo subterráneo | Esclavos de un imperio subterráneo; huida y locura |
| 6 | Jungla, maldición de muerte y tumba mortal | Plaga que impide resucitar; tumba de un dios-trampa |
| 7 | Gigantes en guerra con un orden roto | Jerarquía de gigantes quebrada por la muerte de su dios |
| 8 | Intriga urbana y búsqueda de un tesoro | Ciudad-estado, gremios, un tesoro escondido y cuatro villanos según la estación |
| 9 | Descenso a los infiernos | Una ciudad entera arrastrada a un plano infernal |
| 10 | Invierno eterno en el norte | Una diosa del frío castiga a una región; sacrificios y supervivencia |
| 11 | Carnaval feérico | Feria mágica que roba cosas de quienes la visitan |
| 12 | Cultos elementales | Cuatro profetas, cuatro templos, un ojo que devora |
| 13 | Tumba de trampas legendaria | Prueba de ingenio pura, mortal |
| 14 | Escuela de magia | Academia con política, exámenes y un secreto antiguo |
| 15 | Golpes y robos | Serie de atracos a bóvedas imposibles |
| 16 | Biblioteca-fortaleza | Libros que encierran aventuras dentro de aventuras |
| 17 | Viaje entre planos o por el espacio astral | Barcos que navegan el vacío entre mundos |
| 18 | Guerra de naciones con dragones | Campaña bélica que puede cambiar fronteras del mapa |
| 19 | Pantanos, contrabando y misterio costero | Pueblo pesquero, mansión embrujada falsa, conspiración real |
| 20 | El lich que quiere ser dios (fin del mundo) | Campaña de nivel alto que cierra el arco cósmico del panteón |

### 5.3 Aventuras propias del mundo
Nacen de los conflictos del panteón y las naciones: guerras de sucesión, cismas religiosos, la muerte
de un dios, un tratado secreto, una herejía que resulta ser verdad. Meta: **15 aventuras cortas** y
**3 campañas propias** que solo existen en este mundo, más un sistema de **misiones generadas** a partir
del estado del mundo (para que el contenido no se acabe).

## 6. Plan de sesiones (50)

| Fase | Sesiones | Entregable | Checkpoint |
|---|---|---|---|
| 0. Fundaciones | 1–2 | Decisiones cerradas, reglas de trabajo, estructura de archivos, biblia de estilo, nombre del mundo | **CP1**: tus respuestas |
| 1. Cosmología y panteón | 3–5 | Origen del mundo, planos, 20–30 dioses (dogma, agenda, rivalidades, avatares, herejías), clero y milagros | |
| 2. Mapa y geografía | 6–7 | Continente, regiones, climas, ciudades, rutas; mapa en formato de datos y boceto | **CP2**: mapa ilustrado y tono visual |
| 3. Historia, naciones y culturas | 8–11 | Eras, 8–12 naciones, culturas de cada especie, economía, guerras pasadas | |
| 4. Facciones e intrigas | 12–13 | Sociedades secretas, conspiraciones con relojes, red de secretos | |
| 5. Reglas | 14–17 | Creación de personaje (SRD 5.2 + subclases y especies propias), combate, conjuros, objetos, bestiario base | |
| 6. Psicología y sistema social | 18–20 | Modelo psicológico de PNJ, memoria, reputación, rumores, lealtad, seducción, intimidación, engaño | **CP3**: estilo de retratos |
| 7. Motor e interfaz | 21–26 | Prototipo jugable en el navegador: pantalla 80's, ficha, mapa, guardado, simulación del mundo, narrador IA | **CP4**: pruebas tuyas, capturas, arte de interfaz |
| 8. Inicios de campaña | 27–29 | 10 inicios jugables | |
| 9. Campañas de género | 30–40 | Las 20 campañas: esqueleto completo de cada una y escenas clave escritas; las 5 principales desarrolladas a fondo | **CP5**: prueba de juego de la primera campaña |
| 10. Aventuras propias | 41–45 | 15 aventuras cortas, 3 campañas propias, generador de misiones | |
| 11. Pulido y lanzamiento | 46–50 | Balance, corrección de textos, pruebas, versión de demostración vendible, textos de tienda | **CP6**: arte final, nombre, decisión comercial |

**Qué llamo "sesión"**: un bloque de trabajo mío continuado (una conversación o una vuelta larga del loop).
Al final de cada sesión dejo actualizado `juego/ESTADO.md` con lo hecho y lo siguiente, para que cualquier
sesión nueva retome sin releer todo (ahorro de tokens).

## 7. Factibilidad y calidad esperada (evaluación honesta)

- **Mundo (dioses, mapa, naciones, intrigas, historia)**: muy factible. Calidad esperable: comparable a un
  buen suplemento de ambientación publicado en amplitud y coherencia interna. Necesita tu mirada editorial
  para que tenga una voz propia y no genérica.
- **Reglas SRD y subclases/especies propias**: factible. Calidad buena; el balance fino requiere pruebas con jugadores.
- **Psicología y social**: es lo más ambicioso y lo más valioso. Con el modelo híbrido puedo lograr PNJ que
  recuerdan, guardan rencor, cambian de opinión por razones coherentes y mienten según sus intereses.
  Calidad alta en diseño; la ejecución depende de probarlo mucho.
- **Árbol de posibilidades**: con el modelo C, prácticamente sin límite. Con el modelo A, del orden de
  varios miles de nodos escritos.
- **Motor y prototipo**: factible para una versión web jugable. Para tienda (Steam, móviles) hará falta
  después empaquetado, pruebas en dispositivos y quizás un programador humano para mantenimiento.
- **Lo que no puedo hacer solo**: arte final (lo aportás vos), pruebas con jugadores reales, revisión legal,
  decisiones comerciales, y ejecutar sin que alguien me relance (ver punto 9).

**¿Es novedoso?** Parcialmente, y hay que decirlo con precisión. Ya existen juegos de rol de texto con IA
(AI Dungeon, Hidden Door, Friends & Fables, entre otros). Lo que casi no existe es la combinación de:
reglas 5.5e aplicadas por código (no inventadas por la IA) + un mundo con canon profundo + dioses y naciones
simulados que actúan solos + PNJ con modelo psicológico persistente + estética retro de los 80's + español
como idioma nativo. Esa combinación es un diferencial real y vendible. La estética 80's además tiene público
propio (nostalgia de los juegos tipo *Gold Box*, Sierra y las aventuras de texto).

## 8. Checkpoints: qué te voy a pedir

- **CP1 (ya)**: las respuestas a las preguntas del final.
- **CP2**: un mapa ilustrado a partir de mi boceto de datos; 2 o 3 imágenes de referencia del tono que te gusta.
- **CP3**: retratos de prueba de 3 PNJ (te paso descripción y especificación de tamaño y paleta).
- **CP4**: pantalla de título, marco de interfaz, íconos; además, que juegues el prototipo y me digas qué no funciona.
- **CP5**: ilustraciones de los lugares clave de la primera campaña; tu prueba de juego.
- **CP6**: arte final, nombre definitivo, logo.

Especificación base para las imágenes (se ajusta en CP2): paleta EGA de 16 colores o paleta limitada propia,
resolución lógica de 320×200 escalada, PNG sin compresión con pérdida.

## 9. Cómo trabajo solo y en loop

- Leo `juego/ESTADO.md` y `juego/plan/reglas.md`, hago la siguiente tarea del plan, guardo, actualizo el estado
  y paso a la siguiente, hasta llegar a un checkpoint o quedarme sin margen.
- Para que siga sin que me lo pidas cada vez: usá `/loop` con la instrucción "continuá el plan del juego"
  (sin intervalo, yo marco el ritmo). Me detengo solo en los checkpoints.
- Ahorro de tokens: un índice central, archivos chicos por tema, datos en JSON compacto, y nunca releer
  lo ya cerrado salvo que haga falta.
