# An additional necessary condition for binary sequences of constant periodic autocorrelation and period N ≡ 2 (mod 4)

Juan Luis Linares O. · 30 December 2026 · [ORCID 0009-0007-6510-8409](https://orcid.org/0009-0007-6510-8409)

## What this is

A short note on one open problem. A binary sequence of period `N` has *constant autocorrelation* if its
periodic autocorrelation takes one and the same value at every nonzero shift. For `N ≡ 2 (mod 4)` that value
can only be `+2` or `−2`. Whether such sequences exist is **open problem 3** of Ding (2008).

**What was already published, and is credited as such in the note.** Mertens and Bessenrodt (1997) had already
proved that the value `−2` is impossible for `N > 2`, had already given the necessary condition `3t = u² + 2`
for the value `+2` (their equation 37, with `N = 4t−2`), and had already recorded that examples exist for
`N = 6`. Sections 2.3, 2.4 and 2.5 of the note state these three facts with their source.

**What this note adds.** One further necessary condition: `t − 1` must also be a perfect square. This follows
from the real character of order 2 that exists because `N` is even, and coincides with Schützenberger's
theorem for difference sets of even order. Its application to this problem is what we did not find published.

**What it changes.** Together, the two conditions are the Pell equation `y² − 3x² = 1`, so the admissible
periods drop from

```
N = 2, 6, 22, 26, 66, 902, …        (one condition)
N = 2, 6, 66, 902, 12546, …         (both conditions)
```

In particular `N = 22` and `N = 26` are excluded. Both were searched exhaustively: zero sequences.

## Files

| file | what it is |
|---|---|
| `note.pdf`, `note.tex` | the note, in English |
| `note_es.pdf`, `note_es.tex` | the note, in Spanish |
| `verify.py` | checks every claim that does not need Lean; runs in under a second |
| `search.cpp` | exhaustive search for periods 22 and 26 (35.6 million sequences) |
| `lean/Ding24.lean` | the formal proof, in Lean 4, of the `−2` case |
| `SHA256SUMS.txt` | checksums of every file |

## How to check it

```
python3 -I verify.py
```
prints ten checks and `10 of 10 checks passed`. It verifies the parameter identity, the exhaustive searches up
to period 18, that neither condition implies the other, that the two conditions give exactly the Pell list, the
`(6,1,0)` example, and the summation identity used in the Lean proof.

```
c++ -O3 -std=c++17 -o search search.cpp && ./search 22 && ./search 26
```
runs the two exhaustive searches (a few seconds). Both print `0`.

The Lean file was checked with Lean 4.29.1 over Mathlib: no `sorry`, no `admit`, axioms `propext`,
`Classical.choice`, `Quot.sound`.

## A limitation we state openly

We could not consult the survey by Jungnickel and Pott, *Perfect and almost perfect sequences*, Discrete
Applied Mathematics **95** (1999) 331–359, which is the standard reference on this class of sequences; it is
paywalled. It is entirely possible that the condition added here, or the reduced list, appear in it. Anyone
with access should check that before taking this to be new. We will be grateful for any reference that
corrects this.

No outside person has reviewed these results. The computations were done with S1N, an artificial intelligence
system for optimization created by the author; AI assistants (Claude, and OpenAI Codex/GPT) took part.

## License

CC BY 4.0. See `LICENSE`.
