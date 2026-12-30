# RETIRADA: Una condición necesaria adicional para las sucesiones binarias de autocorrelación periódica constante y periodo N ≡ 2 (mód 4)

Juan Luis Linares O. · 30 de diciembre de 2026 · [ORCID 0009-0007-6510-8409](https://orcid.org/0009-0007-6510-8409) · *[English version](README.md)*

**Esta nota queda retirada. Sus resultados ya estaban publicados por otros autores y la versión 1 contiene errores. Pedimos no citarla y citar los trabajos de abajo.**

## Quiénes demostraron estos resultados

| lo que la versión 1 presentaba como propio | dónde estaba ya publicado |
|---|---|
| la segunda condición (el orden debe ser un cuadrado perfecto, por el teorema de Schützenberger), aplicada a este problema | Jungnickel y Pott [1], sección 2, caso (IIIb) |
| la lista reducida de periodos 6, 66, 902, 12546, 174726, … | Jungnickel y Pott [1], sección 2 y tabla 3 |
| la ecuación de Pell de la que sale esa lista | Niu, Cao y Feng [2], lema 3.5 |
| la exclusión de los periodos 22 y 26 | contenida en el teorema 2.6 de [1]: no existe ninguna para 6 < N ≤ 12545 |

Lo conocido llega mucho más lejos de lo que daba a entender la versión 1: el teorema 3.9 de [2] demuestra que no existe ninguna para 6 < N ≤ 33895685 (numeración de la versión de arXiv).

## Errores de la versión 1

1. Dice que N = 66 es el primer periodo sin decidir. Es falso. Quedó excluido en [1], porque 2⁵ ≡ −1 (mód 33).
2. Dice que no se halló publicación anterior. Tanto [1] como [2] habían salido en la propia búsqueda del autor y no se leyeron antes de publicar.
3. Dice que se consultó el repositorio de conjuntos de diferencias de Gordon. Sus tablas no se consultaron.
4. Tres identificadores de la ficha de Zenodo de la versión 1 llevan a artículos ajenos al tema. Los correctos son 10.1109/18.959271 (Arasu, Ding, Helleseth, Kumar y Martinsen), 10.1109/18.904555 (Ding, Helleseth y Martinsen) y 10.1109/TIT.1977.1055672 (Lempel, Cohn y Eastman).
5. Los agradecimientos nombran a OpenAI Codex/GPT. Se le pidió revisar la nota, pero no entregó ningún texto.

Los recorridos exhaustivos de los periodos 22 y 26 y la demostración en Lean 4 del valor −2 son, hasta donde sabemos, correctos, pero no establecen nada nuevo. El caso del valor −2 está en Mertens y Bessenrodt [3], como ya decía la versión 1.

El autor pide disculpas a los autores de [1] y [2], y a los lectores.

## Referencias

[1] D. Jungnickel y A. Pott, *Perfect and almost perfect sequences*, Discrete Applied Mathematics **95** (1999) 331–359. [doi:10.1016/S0166-218X(99)00085-2](https://doi.org/10.1016/S0166-218X(99)00085-2)

[2] X. Niu, H. Cao y K. Feng, *Binary periodic sequences with 2-level autocorrelation values*, Discrete Mathematics (2020). [doi:10.1016/j.disc.2019.111723](https://doi.org/10.1016/j.disc.2019.111723); versión previa *Non-existence of perfect binary sequences*, [arXiv:1804.03808](https://arxiv.org/abs/1804.03808)

[3] S. Mertens y C. Bessenrodt, *On the ground states of the Bernasconi model*, J. Phys. A: Math. Gen. **31** (1998) 3731–3749. [doi:10.1088/0305-4470/31/16/004](https://doi.org/10.1088/0305-4470/31/16/004)

La versión 1 sigue disponible, sólo como constancia, en [doi:10.5281/zenodo.25797904](https://doi.org/10.5281/zenodo.25797904).
