# PLAN MAESTRO — Juego de rol de texto (mundo propio, estilo 80's, reglas 5.5e)

> Nombre de trabajo del proyecto: **"PROYECTO GRIMORIO"** (provisorio, se elige en la sesión 2).
> Fecha del plan: 8/12/2026 (revisado el mismo día: modelo de librojuego). Duración: **80 sesiones**, 7 checkpoints.
> Lanzamiento en oleadas: versión 1.0 con el mundo y 5 campañas; el resto como expansiones.

---

## 0. Decisiones del autor (8/12/2026)

- Base SRD 5.2, con mucha más variedad propia. Meta: **16 especies propias** con linajes (25 en total con las del SRD)
  y **4 subclases propias por clase** (60 en total con las del SRD). Propuesta extra: una clase propia, el *Hilandero*,
  que manipula las hebras del mundo (ocupa el lugar del artífice, que no está en el SRD).
- Idioma: solo español por ahora; el inglés, como traducción después de la versión 1.0.
- Repositorio: uno nuevo y privado para el juego. Mientras tanto, el trabajo vive en `juego/`, en una rama que no se publica.
- Tono mixto según la aventura. Señas de identidad: villanos (la principal), profundidad psicológica, decisiones
  difíciles con sacrificios necesarios, puzzles, complejidad social, mundo elaborado.

## 1. Qué vamos a construir

Un juego de rol de texto con ilustraciones (paisajes, castillos, enemigos, PNJ), jugable en el navegador, con estética de computadora de los 80's
(pantalla de fósforo o paleta EGA de 16 colores, ilustraciones pixel art, tipografía de terminal),
ambientado en un mundo original con:

- **Panteón** de 20 a 30 deidades con agendas propias, rivalidades, dogmas y herejías.
- **Mapa** de un continente principal más regiones periféricas, planos y un inframundo.
- **8 a 12 naciones** con política interna, economía, ejércitos, religión oficial y secretos.
- **Conflictos** entre naciones, entre dioses y cruzados (naciones usadas por dioses, dioses usados por naciones).
- **Intrigas**: facciones, sociedades secretas, conspiraciones con relojes que avanzan aunque el jugador no mire.
- **Interacción social profunda**: cada personaje no jugador (PNJ) importante tiene un modelo psicológico
  (rasgos, necesidades, miedos, valores, heridas, memoria de lo que el jugador hizo, creencias sobre el jugador).
- **Creatividad**: muchas opciones por escena (5 a 8), incluidas soluciones ingeniosas que solo ve quien tiene
  la clase, el conjuro, el objeto, el dios o el pasado adecuados.
- **Reglas**: creación de personaje, tiradas, combate y conjuros con reglas compatibles con la 5.5e.
- **Inicios de campaña** múltiples y **campañas largas** (ver punto 5).

## 2. Modelo de juego: librojuego ampliado (decisión del autor, 8/12/2026)

**Todo el texto está escrito**, al estilo "Elige tu propia aventura", pero con mucha más profundidad.
Sin IA en el juego: cero costo por partida, funciona sin conexión, y puede salir en web, Steam, móviles
e incluso en papel. Cada campaña tiene **muchos finales, realmente distintos**.

Un árbol puro (cada opción abre dos ramas nuevas) explota y no se termina nunca. Para tener muchos
finales distintos sin escribir millones de páginas se combinan estas técnicas:

1. **Ramas que se trenzan**: los caminos se separan y vuelven a juntarse en escenas clave, pero el jugador
   llega distinto: con otros aliados, heridas, secretos, deudas y reputación. El texto de esas escenas cambia según lo que trae.
2. **Variables de estado** (lo que vuelve el juego profundo): favor de cada dios, reputación con cada nación
   y facción, relación con cada PNJ (confianza, miedo, deseo, rencor), secretos descubiertos, objetos,
   corrupción, cordura, tiempo transcurrido. Las opciones se habilitan o se cierran según ese estado.
3. **Actos con desenlaces que se separan de verdad**: cada campaña tiene 3 actos. Al final de cada acto la
   historia se parte en caminos que no vuelven a juntarse (por ejemplo, salvar la ciudad, entregarla o
   gobernarla). Así salen **15 a 30 finales principales** por campaña, cada uno con su escena final escrita.
4. **Epílogos combinatorios**: después del final, el destino de cada facción, PNJ importante, dios y región
   se arma según las variables. Con 8 o 10 elementos de epílogo y 3 o 4 versiones de cada uno salen
   **cientos o miles de epílogos distintos**.
5. **Opciones por personaje**: clase, especie, trasfondo, dios y habilidades abren caminos exclusivos.
   Un pícaro, un clérigo y un brujo no juegan la misma campaña.
6. **Tiradas de dados** (reglas 5.5e) en los momentos de riesgo: el fracaso también abre caminos, no solo la muerte.
7. **Mundo persistente**: lo que pasa en una campaña cambia el mapa, los dioses y las naciones en las siguientes
   (se puede importar el personaje y el estado del mundo).

**Tamaño por campaña** (referencia: un librojuego clásico tiene unas 400 secciones y casi siempre un solo final bueno):

| Tipo | Escenas escritas | Palabras | Finales principales | Imágenes |
|---|---|---|---|---|
| Insignia | 600–900 | 120–180 mil | 25–30 | 40–60 |
| Mediana | 300–450 | 50–80 mil | 12–18 | 20–30 |
| Corta (aventura) | 80–150 | 15–25 mil | 5–8 | 8–12 |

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
   atribución CC-BY, términos de uso).

## 4. Arquitectura técnica (propuesta)

- **Contenido** separado del código: biblia del mundo en Markdown (para leer) y datos en JSON
  (dioses, naciones, PNJ, lugares, objetos, escenas). Un único archivo índice para no releer todo cada sesión.
- **Motor** en JavaScript/TypeScript, corre en el navegador: reglas SRD (dados, combate, conjuros), variables de estado
  (favor divino, reputación, relaciones con PNJ), estado del mundo entre campañas, guardado de partidas.
- **Lenguaje de escritura: Ink** (de inkle, código abierto, licencia MIT, usado en *80 Days* y *Heaven's Vault*).
  Está hecho para narrativa ramificada con variables, se escribe de forma compacta (ahorra tokens), corre en
  el navegador y se puede llevar a Unity para Steam y móviles. Los dados y el combate los resuelve el motor en JavaScript.
- **Herramientas de control**: un verificador automático que recorre cada campaña y avisa de escenas sin salida,
  finales inalcanzables, variables que nunca se usan e imágenes faltantes.
- **Interfaz 80's**: pantalla de texto con efecto CRT, paleta EGA, ilustración de cada escena importante (paisajes, castillos, enemigos, PNJ),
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

## 6. Plan de sesiones (80)

Ritmo realista de escritura: unas 15 a 25 mil palabras terminadas por sesión. Por eso el plan pasa de 50 a 80
sesiones y el contenido sale en oleadas: primero una versión 1.0 que se pueda vender, después expansiones.

| Fase | Sesiones | Entregable | Checkpoint |
|---|---|---|---|
| 0. Fundaciones | 1–2 | Decisiones cerradas, reglas de trabajo, estructura de archivos, guía de estilo, nombre del mundo | **CP1**: tus respuestas |
| 1. Cosmología y panteón | 3–5 | Origen del mundo, planos, 20–30 dioses (dogma, agenda, rivalidades, herejías), clero y milagros | |
| 2. Mapa y geografía | 6–7 | Continente, regiones, ciudades, rutas; boceto del mapa | **CP2**: mapa ilustrado y tono visual |
| 3. Historia, naciones, culturas | 8–11 | Eras, 8–12 naciones, culturas de cada especie, guerras pasadas | |
| 4. Facciones e intrigas | 12–13 | Sociedades secretas, conspiraciones, red de secretos | |
| 5. Reglas | 14–16 | Creación de personaje (SRD 5.2 + subclases y especies propias), tiradas, combate, conjuros, bestiario base | |
| 6. Sistema de estado y social | 17–18 | Variables de reputación, favor divino, relaciones con PNJ y su psicología, plantillas de escenas sociales | |
| 7. Motor e interfaz | 19–23 | Prototipo jugable: pantalla 80's, imágenes, ficha, mapa, guardado, motor Ink, verificador | **CP3**: arte de interfaz y retratos de prueba |
| 8. Campaña inicial (corta) | 24–25 | Primera aventura completa y jugable, de punta a punta | **CP4**: la jugás y me das tu opinión; imágenes de la campaña |
| 9. Inicios de campaña | 26–27 | 10 inicios jugables que conectan con las campañas | |
| 10. Campañas insignia 1–4 | 28–51 | 4 campañas grandes (horror gótico, megadungeon del mago loco, intriga urbana, guerra de dioses) | **CP5**: imágenes de cada una, a medida que avanzan |
| 11. Versión 1.0 | 52–56 | Pulido, balance, corrección, demo, textos de tienda | **CP6**: arte final, nombre, logo, decisión comercial |
| 12. Expansiones | 57–80 | 8 campañas medianas y 6 aventuras cortas (resto de los géneros del punto 5.2 y aventuras propias) | **CP7**: imágenes por expansión |

Las 20 campañas de género y las aventuras propias que no entren en las 80 sesiones quedan diseñadas
(sinopsis, actos, finales, PNJ) para expansiones futuras.

**Qué llamo "sesión"**: un bloque de trabajo mío continuado (una conversación o una vuelta larga del loop).
Al final de cada sesión dejo actualizado `juego/ESTADO.md` con lo hecho y lo siguiente, para que cualquier
sesión nueva retome sin releer todo (ahorro de tokens).

## 7. Factibilidad y calidad esperada (evaluación honesta)

- **Mundo (dioses, mapa, naciones, intrigas, historia)**: muy factible. Calidad comparable a un buen suplemento
  de ambientación publicado. Necesita tu mirada editorial para tener voz propia.
- **Escritura de campañas**: factible y es donde más rindo. El límite es el volumen, no la capacidad: por eso las oleadas.
  La prosa sigue una guía de estilo y una revisión contra los tics de escritura automática.
- **Muchos finales distintos**: con la estructura del punto 2 es factible. 25–30 finales escritos por campaña
  grande y cientos de epílogos combinados es más de lo que ofrece casi cualquier librojuego publicado.
- **Psicología y social**: con variables de relación y escenas que cambian según ellas, los PNJ recuerdan,
  guardan rencor y cambian de opinión por razones coherentes. Es menos libre que con IA, pero más pulido y controlado.
- **Reglas SRD y contenido propio**: factible; el balance fino requiere pruebas con jugadores.
- **Motor**: Ink más una interfaz web es tecnología probada; el riesgo técnico es bajo.
- **Lo que no puedo hacer solo**: arte (lo aportás vos), pruebas con jugadores reales, revisión legal,
  decisiones comerciales, y ejecutar sin que alguien me relance (ver punto 9).

**¿Es novedoso?** Los librojuegos digitales existen (*Sorcery!*, *Fighting Fantasy*, *Choice of Games*,
*Fallen London*). El diferencial está en la combinación: un mundo propio muy profundo con dioses y naciones
que cambian entre campañas, reglas 5.5e con todas las clases, muchos finales realmente distintos por campaña,
ilustración de los 80's y español como idioma nativo. En español casi no hay competencia de este tipo.

## 8. Checkpoints: qué te voy a pedir

- **CP1 (ya)**: las respuestas a las preguntas pendientes.
- **CP2**: un mapa ilustrado a partir de mi boceto; 2 o 3 imágenes de referencia del tono que te gusta.
- **CP3**: pantalla de título, marco de interfaz y retratos de prueba de 3 PNJ.
- **CP4**: que juegues la primera aventura; sus imágenes.
- **CP5 y CP7**: imágenes de cada campaña.
- **CP6**: arte final, nombre definitivo, logo.

Para cada campaña te entrego una **lista de imágenes** (`imagenes.md`) con código, tipo (paisaje, castillo,
enemigo, PNJ, objeto), descripción, encuadre y paleta. Vos las generás o encargás, me las mandás con ese
código como nombre de archivo y yo las integro.

Especificación base para las imágenes (se ajusta en CP2): paleta EGA de 16 colores o paleta limitada propia,
resolución lógica de 320×200 escalada, PNG sin compresión con pérdida.

## 9. Cómo trabajo solo y en loop

- Leo `juego/ESTADO.md` y `juego/plan/reglas.md`, hago la siguiente tarea del plan, guardo, actualizo el estado
  y paso a la siguiente, hasta llegar a un checkpoint o quedarme sin margen.
- Para que siga sin que me lo pidas cada vez: usá `/loop` con la instrucción "continuá el plan del juego"
  (sin intervalo, yo marco el ritmo). Me detengo solo en los checkpoints.
- Ahorro de tokens: un índice central, archivos chicos por tema, datos en JSON compacto, y nunca releer
  lo ya cerrado salvo que haga falta.
