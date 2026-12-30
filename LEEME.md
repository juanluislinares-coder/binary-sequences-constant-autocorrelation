# Una condición necesaria adicional para las sucesiones binarias de autocorrelación periódica constante y periodo N ≡ 2 (mód 4)

Juan Luis Linares O. · 30 de diciembre de 2026 · [ORCID 0009-0007-6510-8409](https://orcid.org/0009-0007-6510-8409)

## Qué es esto

Una nota corta sobre un problema abierto. Una sucesión binaria de periodo `N` tiene *autocorrelación constante*
si su autocorrelación periódica toma un mismo valor en todos los desplazamientos no nulos. Para `N ≡ 2 (mód 4)`
ese valor sólo puede ser `+2` o `−2`. Si tales sucesiones existen es el **problema abierto 3** de Ding (2008).

**Lo que ya estaba publicado, y así se acredita en la nota.** Mertens y Bessenrodt (1997) ya habían demostrado
que el valor `−2` es imposible para `N > 2`, ya habían dado la condición necesaria `3t = u² + 2` para el valor
`+2` (su ecuación 37, con `N = 4t−2`) y ya habían dejado constancia de que hay ejemplos para `N = 6`. Las
secciones 2.3, 2.4 y 2.5 de la nota recogen esos tres hechos con su fuente.

**Lo que esta nota añade.** Una condición necesaria más: `t − 1` tiene que ser además un cuadrado perfecto.
Sale del carácter real de orden 2 que existe porque `N` es par, y coincide con el teorema de Schützenberger
para conjuntos de diferencias de orden par. Su aplicación a este problema es lo que no hallamos publicado.

**Qué cambia.** Las dos condiciones juntas son la ecuación de Pell `y² − 3x² = 1`, así que los periodos
admisibles pasan de

```
N = 2, 6, 22, 26, 66, 902, …        (una sola condición)
N = 2, 6, 66, 902, 12546, …         (las dos)
```

En particular quedan fuera `N = 22` y `N = 26`. Los dos se recorrieron enteros: cero sucesiones.

## Archivos

| archivo | qué es |
|---|---|
| `note.pdf`, `note.tex` | la nota, en inglés |
| `note_es.pdf`, `note_es.tex` | la nota, en español |
| `verify.py` | comprueba todo lo que no necesita Lean; tarda menos de un segundo |
| `search.cpp` | recorrido exhaustivo de los periodos 22 y 26 (35,6 millones de sucesiones) |
| `lean/Ding24.lean` | la demostración formal, en Lean 4, del caso `−2` |
| `SHA256SUMS.txt` | las sumas de comprobación de cada archivo |

## Cómo comprobarlo

```
python3 -I verify.py
```
imprime diez comprobaciones y `10 of 10 checks passed`. Verifica la identidad de parámetros, los recorridos
exhaustivos hasta el periodo 18, que ninguna condición implica la otra, que las dos juntas dan exactamente la
lista de Pell, el ejemplo `(6,1,0)` y la identidad de suma que usa la prueba en Lean.

```
c++ -O3 -std=c++17 -o search search.cpp && ./search 22 && ./search 26
```
corre los dos recorridos exhaustivos (unos segundos). Los dos imprimen `0`.

El archivo de Lean se comprobó con Lean 4.29.1 sobre Mathlib: sin `sorry`, sin `admit`, axiomas `propext`,
`Classical.choice` y `Quot.sound`.

## Una limitación que declaramos de frente

No pudimos consultar el artículo de revisión de Jungnickel y Pott, *Perfect and almost perfect sequences*,
Discrete Applied Mathematics **95** (1999) 331–359, que es la referencia obligada de esta clase de sucesiones;
su acceso es de pago. Es perfectamente posible que la condición que aquí se añade, o la lista reducida,
figuren en él. Quien tenga acceso debería comprobarlo antes de dar esto por nuevo. Agradeceremos cualquier
referencia que lo corrija.

Ninguna persona ajena ha revisado estos resultados. Los cálculos se hicieron con S1N, una inteligencia
artificial de optimización creada por el autor; participaron asistentes de inteligencia artificial (Claude y
OpenAI Codex/GPT).

## Licencia

CC BY 4.0. Ver `LICENSE`.
