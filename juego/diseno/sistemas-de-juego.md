# Sistemas de juego: muerte, guardado, héroes, trofeos y vínculos

Decisiones del autor del 8/12/2026, con la propuesta de diseño que las implementa.

## 1. Muerte

En Urdamar se muere para siempre. Morir es cortar la hebra: Morvath la corta y la hebra vuelve al telar.

Reglas para que la muerte sea justa (el defecto clásico de los librojuegos es morir por elegir la puerta equivocada sin aviso):

1. **Toda muerte se puede anticipar.** Antes de una opción mortal hay una señal en el texto: un olor, un cadáver,
   una advertencia de un PNJ, una tirada de Percepción que la revela. Quien muere tiene que poder decir "lo vi venir".
2. **Tres caminos a la muerte**: el combate (dados, puntos de golpe), el riesgo elegido (una opción claramente peligrosa)
   y la acumulación (corrupción, cordura, rencor de un villano, una deuda que vence).
3. **Casi siempre hay una salida antes del final**: huir, rendirse, suplicar, pactar. Rendirse abre ramas propias
   (prisión, esclavitud, deuda con el villano), a veces de las mejores de la campaña.
4. **La resurrección existe y tiene precio** (Ley del Hilo). Si un aliado puede resucitar al héroe, el juego cobra:
   el aliado muere, un PNJ querido pierde años, un pueblo entero sufre, o el héroe vuelve con una marca permanente.
   Es una decisión del jugador, no un botón de reintento. Si nadie puede resucitarlo, la muerte es definitiva.
5. **Cada muerte se registra** con su crónica y, si corresponde, un trofeo (ver punto 4).

## 2. Guardado

Dos modos, que se eligen al crear el héroe y no se cambian:

**Modo Leyenda (el modo principal)**: guardado automático en cada decisión, una sola partida por héroe,
sin recargar. Si el héroe muere, muere. Las decisiones no se deshacen.

**Modo Crónica (para jugadores que prefieren historia antes que riesgo)**: un punto de retorno al comienzo de cada acto.
Si el héroe muere, vuelve al comienzo del acto con una cicatriz (una penalidad o un recuerdo que cambia algún diálogo).
El jugador no puede probar todos los finales desde ahí, porque **los finales dependen de las decisiones de toda la campaña**:
volver al acto 3 no reabre los finales que se cerraron en el acto 1. Para verlos hay que jugar de nuevo, con otro héroe u otras decisiones.

Los dos modos dan trofeos de finales. Los trofeos de hazaña difíciles (terminar sin morir, terminar sin resucitar a nadie)
solo se ganan en Modo Leyenda, y el salón de héroes marca con un sello a los héroes de Leyenda.

Protección técnica: la partida se guarda con firma de integridad; cerrar el juego en medio de una escena no la deshace.

## 3. Héroes y progresión: la Crónica del mundo

Propuesta: **héroes mortales en un mundo que recuerda**. Combina las dos ideas.

- El jugador abre una **Crónica**: una partida del mundo entero. Dentro de ella juega campañas con uno o varios héroes.
- **Si el héroe sobrevive, sigue**: lleva su nivel, objetos, vínculos, enemigos y reputación a la siguiente campaña.
  Cada campaña tiene un rango de niveles (la inicial, 1 a 4; la gótica, 3 a 10; la del lich, 15 a 20).
- **Si el héroe muere o se retira, la Crónica sigue con un héroe nuevo**, y el mundo recuerda al anterior:
  su tumba, su espada perdida, los PNJ que lo amaron o lo odian, las consecuencias de lo que hizo.
- **Un héroe caído o corrompido puede volver como villano.** Si un héroe terminó una campaña con un final oscuro
  (un pacto, una traición, el poder del villano), puede aparecer en una campaña posterior como antagonista del héroe nuevo,
  con su historia real, sus decisiones y sus palabras. Es la característica más original del juego y la más fácil de comunicar.
- Un héroe nuevo puede empezar cualquier campaña en su nivel mínimo; el juego le ofrece un pasado
  (3 a 5 decisiones de trasfondo) para que llegue con historia.
- El estado del mundo (qué nación cayó, qué dios ganó fieles, qué villano sigue vivo) se arrastra entre campañas de la misma Crónica.
- Se pueden tener varias Crónicas en paralelo: mundos distintos con historias distintas.

## 4. Trofeos y crónicas de héroes

### 4.1 El Salón de los Héroes

Cada héroe que termina, muere o se retira entra al Salón con:
- Retrato, nombre, especie, clase, dios, nivel alcanzado.
- **Crónica**: una reseña de 150 a 300 palabras que cuenta qué hizo y cómo llegó a su final. Se arma con fragmentos escritos
  que dependen de las variables de la campaña (a quién salvó, a quién sacrificó, a quién amó, cómo trató al villano).
  Ejemplo de estructura: origen → primera decisión importante → el sacrificio → el vínculo → el final → epitafio.
- **Epitafio**: una línea, elegida según su final ("Hizo un trato con la niebla y la niebla cumplió").
- Trofeos ganados por ese héroe.

### 4.2 Catálogo de trofeos

| Categoría | Qué premia | Por campaña grande (aprox.) |
|---|---|---|
| Finales | Cada final principal; con su crónica | 25–30 |
| Villanos | Cada forma de terminar con un villano (matarlo, burlarlo, redimirlo, aliarse, dejarlo ganar) | 5–8 |
| Corazón | Cada vínculo llevado a su desenlace (romance, amistad, rivalidad, traición) | 6–10 |
| Sacrificios | Cada dilema mayor resuelto, en cada sentido | 6–9 |
| Ingenio | Puzzles resueltos sin pistas; soluciones de clase o especie | 5–10 |
| Muertes | Muertes memorables (ver abajo) | 8–15 |
| Secretos | Descubrir verdades ocultas, incluidas las del mundo por niveles | 3–6 |
| Dioses | Favor máximo, apostasía, milagros obtenidos | 2–4 |
| Leyenda | Hazañas difíciles, solo en Modo Leyenda | 3–5 |
| Crónica | Logros entre campañas: llevar un héroe de nivel 1 a 20, que un héroe tuyo vuelva como villano y sea vencido | globales |

**Trofeos de muerte**: morir también se colecciona, con humor negro y respeto, como homenaje a los librojuegos.
Ejemplos: "Lo vio venir" (morir después de ignorar tres advertencias), "El huésped sagrado" (morir por romper la ley de Haldor),
"Dejó buena impresión" (que el villano mencione tu muerte en la campaña siguiente).

Cada trofeo tiene nombre, una línea de texto, una insignia ilustrada al estilo de un parche o emblema cromado (se puede reusar por categoría) y rareza
(común, raro, épico, legendario) según el porcentaje de jugadores que lo consigan.

## 5. Vínculos: amor, amistad, rivalidad

Muchas líneas, todas con consecuencias. Diseño:

- **Por campaña grande**: al menos 3 romances posibles, 2 amistades profundas, 1 rivalidad y 1 vínculo con el villano
  o un teniente (atracción, respeto, obsesión). Por campaña mediana: 2 romances, 1 amistad, 1 rivalidad.
- **Cada romance tiene arco propio**: encuentro, tensión, prueba, crisis y desenlace. Los desenlaces posibles incluyen
  unión, separación, traición, sacrificio (uno muere por el otro), y rechazo con dignidad.
- **Psicología del PNJ**: cada vínculo usa las variables `rel_<pnj>_conf`, `_miedo`, `_deseo`, `_rencor`. Un PNJ recuerda
  lo que el héroe hizo con otros: celos, decepción por una crueldad, admiración por un sacrificio.
- **Los romances chocan con los dilemas**: a veces el sacrificio necesario es la persona amada, o salvarla condena a otros.
- **Orientación y género**: el jugador elige con quién; los PNJ románticos tienen su propia orientación, coherente con su personaje.
- **Romances entre campañas**: la pareja de un héroe que sobrevive puede acompañarlo, esperarlo, tener hijos,
  morir, o volverse enemiga si el héroe cambió. Si el héroe muere, la pareja aparece en la campaña siguiente, con su duelo.
- **Romances con villanos**: posibles en algunas campañas; abren finales propios, casi nunca felices.
- **Contenido**: romántico y adulto en lo emocional; las escenas sexuales no se muestran (fundido a negro), para no
  limitar la clasificación por edad ni las tiendas donde se puede vender. Se puede revisar más adelante.
