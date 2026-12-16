# Encargo: Romanza «El eco que responde distinto» (examen, `lento-chelo`, versión m28)

> F0. Lo que fija el encargo del examen y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo y piano (`violonchelo-piano`) | encargo |
| Estilo | romántico | encargo |
| Carácter / tipo | romanza (lento cantabile) | encargo («nocturno o romanza») + semilla §1 entre los dos: 2 → romanza |
| Tonalidad | re menor; B en Fa mayor (la relativa) | encargo + semilla (relativa o subdominante): 1 → relativa |
| Compás | 6/8 | encargo |
| Tempo | ♩. = 50 (*Lento cantabile*) | encargo |
| Duración objetivo | ~1 min 45 s (43 c. × 2 pulsos ÷ 50) | encargo: 36–44 c. |
| Forma | ternaria breve: intro 1 c. · A 16 (8 + 8) · B 8 + retransición 3 · A′ 10 con el clímax · coda 5 | encargo (A 16, B ~12, A′ variado que cierra en la tónica, intro ≤ 2 c.) |
| Imagen poética | «Un eco que responde distinto» | semilla §5: 18 |
| Recurso firma | apoyatura cromática recurrente en el culminante de cada frase | semilla §6: 8 |
| Modo | autónomo (examen) | encargo del examen |
| Versión del método | 2 (`[obra] version_metodo = 2`; nota «m28», método 2.4 «canon») | skill |

## Petición literal (examen, `examen/encargos.toml`, id `lento-chelo`)

> Lento cantabile (nocturno o romanza) para violonchelo y piano, en re menor, 6/8, ♩. = 50, de 36 a 44 compases.
> Forma ternaria breve: A de 16 c., B de unos 12 c. en la relativa o en la subdominante, y A′ variado que cierra en
> la tónica. El violonchelo canta; el piano acompaña y dialoga. Estilo romántico. Sin introducción de más de 2 compases.

## Semillas tiradas y descartadas

Una sola tirada (`python -c "import random; ..."`, 16-12-2026):
- carácter entre los dos que admite el encargo (1 nocturno, 2 romanza) → **2, romanza**: aceptada. La romanza pide
  canto amplio y ternura más que la barcarola del nocturno; nos aleja además del último lento del catálogo (el
  Nocturno de las dos orillas, barcarola en 6/8).
- región de B (1 relativa, 2 subdominante) → **1, Fa mayor**: aceptada.
- imagen (§5, 1–20) → **18, «un eco que responde distinto»**: aceptada. Encaja con «el piano acompaña y dialoga»:
  cada frase del violonchelo tiene su eco en el piano, y el eco nunca repite igual.
- recurso firma (§6, 1–20) → **8, apoyatura cromática recurrente en el culminante de cada frase**: aceptada. Se une
  a la promesa (el Sol♯, `[concepto]` del plan): la apoyatura cromática Sol♯→La del primer culminante es la nota que
  la obra reinterpreta.

No se descartó ninguna.

## Comprobación contra el catálogo

Últimas 3 obras de `obras/catalogo.md`:
- Scherzo del reloj (sol mayor, 3/4 a un pulso; firma: canon a un tiempo en el regreso);
- Vals del último baile (do menor, 3/4; promesa del Mi♮, la «puerta» iv–N6–V);
- Nocturno de las dos orillas (fa♯ menor, 6/8 barcarola; promesa Sol♮ → napolitana en ff en el clímax; recitativo).

No se repite la tonalidad (re menor la fija el encargo; las tres últimas son sol, do y fa♯). La forma ternaria la fija
el encargo; la del Nocturno tenía recitativo y transición, aquí no. El recurso firma es nuevo. Cuidado con dos rasgos
del Nocturno: su color firma fue la **napolitana** y su clímax fue **armónico** en el regreso; aquí el color firma
será la **sexta aumentada** (que nace de la promesa Sol♯) y el clímax será **textural** (`clim.tipo`: el eco se
alcanza a sí mismo; el piano y el violonchelo se solapan en estrecho).

Carácter: lento (♩. = 50, por debajo de 100 pulsos) → paquete `references/paquetes/lento.md`, leído entero.
