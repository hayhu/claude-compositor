# Investigación (F1) · Vals en la menor (examen m29, `vals`)

Lecturas: `memoria/perfil-gusto.md`, `memoria/errores-frecuentes.md`, `references/estilos/romantico.md`,
`references/paquetes/rapido.md` (entero), `references/caracteres.md` §0 y §5.2 (vals de concierto),
`references/obra-completa.md` §9, §11 y §13, `references/concepcion.md` (P1–P5).

## 1. El andamio: Chopin, Vals op. 69 n.º 2, en si menor (`repertorio/corpus/chopin-op69-2.ly`)

Es uno de los modelos de vals de `caracteres.md` §5.2 y está en `repertorio/corpus.toml` (piano solo, ♩ = 152,
176 c. con las repeticiones desplegadas). Se toma **la forma, las proporciones y el mapa de repeticiones** de su
primera página, A–B–A (c. 1–16, 33–48, 49–64), que es exactamente la forma del encargo: A en menor, B en la relativa
mayor, A′. No se toma ni una nota. Lo leí con `partitura_texto.py` (sin plan).

| Unidad | Compases | Qué es | Qué vuelve y qué cambia debajo |
|---|---|---|---|
| A, antecedente | 1–8 | presentación 2 + 2 (tónica / dominante) y continuación que sube a la cima D6 (c. 6) y baja en corcheas a la semicadencia (c. 8) | — |
| A, consecuente | 9–16 | c. 9–12 repiten melodía, bajo y armonía de c. 1–4 **con una sola nota del bajo cambiada** (c. 11: Fa♯2 en lugar de La♯2); c. 13–16 nuevos, hacia la cadencia en i | rep. inmediata: un cambio colocado (el bajo) y la cadencia |
| (A repetido) | 17–32 | repetición de signo, literal | — |
| B, en re mayor (relativa) | 33–48 | otro pie: negra con puntillo + tres corcheas (A vivía en corcheas giratorias); el bajo alterna V–I (Do♯3–Re3); 8 + 8, la segunda frase empieza como la primera con otro bajo (c. 40–41, Fa♯) y la cima de la obra, Fa♯6 *f* (c. 47) | la 2.ª frase de B cambia el bajo bajo la misma melodía |
| retransición | 47–48 | desde la cima, una bajada cromática en corcheas (Re6–Do♯6–Do6–Si5–La♯5–La5) que desemboca sin cesura en A′ | — |
| A′ | 49–64 | la melodía de A con la superficie variada (cabeza cromática Sol♯5–Sol5–Fa♯5; *sf* en el 3.er tiempo tras un silencio, c. 50, 52); bajo de A | capa cambiada: la superficie de la melodía y la articulación |

**Proporciones del modelo** (A 16 · B 16 · A′ 16): A 33 %, B 33 %, A′ 33 %; el clímax (c. 47) cae al final de B,
al ~73 % de las 48 c. de la unidad A–B–A′. Nuestro encargo fija A 16 · B 16 · A′ ≤ 16 con coda; el andamio confirma
el sitio del clímax (final de B → regreso) y la retransición corta que sale de la cima.

**Qué hará la m.d. del piano** (el andamio es de piano solo y la obra es un dúo): en Chopin la m.d. canta y la m.i.
hace el vals. Aquí canta el violín, así que **el vals completo va en la m.i.** (bajo en el 1 y acorde en el 2–3, como
en el modelo) y la m.d. queda libre para una línea propia: voz interior con notas que se mueven cuando el violín se
queda (A), el tema de B (el piano canta, P2/`piano.portador`), contracanto en A′ y la cabeza del tema en la coda. Así
se evita también el «oom-pah» en la m.d. (`piano.socio`: acordes a contratiempo de la m.d.).

## 2. Rasgos técnicos que se emularán (`proc.rasgos`)

1. **(El bajo.) El bajo prolonga la tónica con bordaduras bajo i–V–V–i** (Chopin op. 69/2, c. 1–4: Si2–Do♯3–La♯2–Si2
   bajo i–V4/3–V6/5–i; la melodía gira encima). Se emulará en A (c. 1–4): La2–Sol♯2–Si2–La2 bajo i–V6/5–V4/3–i.
   Y su **único cambio colocado en el consecuente** (c. 11 del modelo: otra nota del bajo bajo la misma melodía): en
   nuestro consecuente la presentación repite bloque y cambia **una** nota del bajo, en el 3.er compás (`rep.inmediata`).
2. **B en la relativa con su propio pie** (Chopin op. 69/2, c. 33–48: negra con puntillo + corcheas frente a las
   corcheas giratorias de A). Aquí el principio, no la figura: A vive en «negra con puntillo–corchea–negra | tres
   negras con la última ligada»; B vivirá en **notas largas que cruzan la barra** (blanca en el 2.º tiempo ligada:
   un vals «a dos aguas» que se ensancha, el paisaje que se abre), con el bajo que sube por grados (`forma.b-pie-rapido`).
3. **El clímax al final de B y la retransición que sale de la cima** (Chopin op. 69/2, c. 47–48: Fa♯6 *f* y bajada
   cromática en corcheas que cae en A′ sin cesura). Aquí: la cima al final de B (c. 29, 6/4 cadencial de la menor tras
   la sexta alemana) y la bajada sobre el pedal de dominante, que liquida el giro de la cabeza (c. 30–32).
4. **La figura del vals respira sin cambiar de armonía** (Brahms, Vals op. 39 n.º 15, c. 1–2: el bajo baja la 8.ª
   en el compás par, La♭2 | La♭1, y el acorde del 3.er tiempo va en otra disposición que el del 2.º). Se emulará en la
   m.i. de toda la obra: el acorde del 3.er tiempo, más grave o con otra nota arriba, y el bajo que cambia de octava en
   los compases de pedal; contra el «chunda-chunda idéntico» (`caracteres.md` §0 y §5.2).
5. **La hemiolia en la cadencia** (Brahms, rasgo general de sus valses y de su escritura: `repertorio-referencia.md`,
   «hemiolias»): la cadencia final del vals (c. 41–42) se ensancha en hemiolia en el bajo, sin romper el pulso.

Plantilla de género (`forma.plantillas`, `obra-completa.md` §13): «Danza (vals): A (16 + 16)–B–A–trío–A + coda;
clímax en el trío o la coda». El encargo fija una página A–B–A′ más corta y el andamio real manda: el clímax va al
final de B (lírico).

## 3. Errores frecuentes que más amenazan a esta obra (`memoria/errores-frecuentes.md`)

- **Bajo inquieto en lo rápido** (camina por inversiones, una nota por pulso): aquí el bajo da una nota por compás y
  repite o se queda donde la melodía repite (dúo primero, `dos-voces.md`).
- **«Chunda-chunda» idéntico y «oom-pah» en la m.d.**: el vals va en la m.i., con la disposición que respira (rasgo 4);
  la m.d. tiene línea.
- **Piano cambiante** (el Vals del último baile cambiaba de papel cada 1,6 c.): una figura por sección.
- **El clímax en bloques que borran el vals** (apoteosis del Vals del último baile): el bajo en el 1 y el acorde en el
  2–3 siguen en la cima (`clim.caracter`).
- **Cadencias de fórmula** (Cad64 en cada cadencia): dos 6/4 cadenciales en toda la obra (c. 29 y c. 41).
- **Tema «simplón»** (escucha del cuaderno): el tema nace rico (`sup.riqueza-tema`): un acorde de color en su
  continuación (vii°7/V con el Fa♯), una voz interior que se mueve, un giro propio y corcheas en la continuación.
- **Parecido con *Para Elisa*** (Mi–Re♯–Mi en la menor): el giro de la cabeza es Mi–Fa–Mi (bordadura superior, ♭6̂),
  nunca la oscilación Mi–Re♯.
- **Escalera de compases iguales hacia el clímax**: la subida de B2 cambia la figura (las corcheas del piano entran
  en c. 27) y el bajo baja en cuña.
- **Tempo**: ♩ = 144 es el techo (`tempo.techo`); solo *rit.* escritos en las costuras y el final.
- **Final abierto** (no le gusta al usuario): CAP en el c. 42 y coda plagal con la tónica en el violín.

## 4. Gusto del usuario que pesa aquí

Lo cantable y que vuelve (el tema entero tres veces); el piano cantando en un tramo largo (B1); cambios de sección
que se oyen venir (la retransición sobre la dominante y la entrada de B preparada por el 3.er tiempo de c. 16); un
cierre que se oye como cierre (CAP + coda plagal).
