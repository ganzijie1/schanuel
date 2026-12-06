# Hermite--Padé at the log2-log3 endpoint has a spectral-margin failure

## Status

`EXPLICIT LOW-DIMENSIONAL TEST / SPECTRAL-COST OBSTRUCTION / MIGRATABLE RLI GATE`.

The recent two-level Hermite--Padé constructions for

\[
 \lambda_1=\log(1+1/N),
 \qquad
 \lambda_2=\log(1+2/N)                                  \tag{0.1}
\]

prove irrationality of `lambda_1 lambda_2` for large `N`, but explicitly
leave `N=1`, namely `log 2 log 3`, open. The failure is quantitative rather
than a collision of characteristic roots.

## 1. The determinant mechanism

The constructions use a vector of target functions containing

\[
              1,\quad \log(1+1/t),\quad \log(1-1/t),\quad
              \log(1+1/t)\log(1-1/t),                       \tag{1.1}
\]

and type-II Rodrigues forms with contact order growing linearly in `n`.
Creative telescoping gives a recurrence in `n` for the remainders. A
characteristic-root certificate isolates the dominant solution, while a
nonzero terminal determinant and backward recurrence prevent the remainder
from vanishing identically.

The arithmetic conclusion requires a strict exponential margin

\[
              \varpi=\frac{a}{c-g}>1,                      \tag{1.2}
\]

where `a` is the analytic decay exponent, `c` the denominator/height cost,
and `g` the available divisibility or content gain.

## 2. Why `N=1` is not a routine parameter improvement

For the ratio-two family the certified margin remains below one until the
large-`N` threshold. The extensive shape scan in the endpoint analysis finds
best two-level forms with effective margin only about `0.57` after known
coordinate, 2-adic, and holonomy gains; the best raw shapes are lower. For
the conic family the decisive root crosses the threshold only near the
reported large values of `z`. At `N=1`, `z=2` is not a root-separation
failure: the roots can be separated, but their decay cannot pay the
arithmetic denominator cost.

Thus increasing the interpolation order or adding ordinary theta jets does
not close the endpoint. One needs a new source of `g` or a different
recurrence whose dominant root has a strictly better decay/cost ratio.

## 3. Translation to the Schanuel cylinder

For RLI-curve/RLI-rotund, the analogous target vector would contain the
cofactor-dependent logarithmic functions and their products. A successful
relative Hermite--Padé proof would require all of the following:

\[
 \begin{array}{ll}
 (a)&\text{a fixed algebraic fibre model and a uniform contact construction;}\\
 (b)&\text{a creative-telescoping recurrence over its coefficient field;}\\
 (c)&\text{uniform characteristic-root separation on the selected fibre;}\\
 (d)&\text{a nonzero terminal minor and backward nonvanishing;}\\
 (e)&\text{an arithmetic denominator exponent `c` and a genuine fibre}\\
    &\text{divisibility/conjugate-matching gain `g` with `a/(c-g)>1`.}
 \end{array}                                                     \tag{3.1}
\]

Rotundity supplies none of (c)--(e). The selected fibre `s=log q` is
transcendental, so its arithmetic denominator and Galois-conjugate gain are
not defined until an APR-type realization is constructed. A determinant
with only (a)--(d) proves local nonvanishing, not RLI-2.

## 4. Holonomy as a possible replacement

Arithmetic holonomy bounds and irreducibility of a minimal differential
operator can replace part of the explicit denominator calculation. This is
effective when the evaluation point is algebraic and the holonomy inequality
has positive margin. It does not create an arithmetic point for `s=log q`,
and it does not supply the missing fibre gain. In particular, holonomy does
not turn the selected transcendental cylinder point into a finite Galois
packet.

## 5. Verdict

`PROVED`: the `log 2 log 3` endpoint fails the known Hermite--Padé route by
an explicit decay-versus-denominator margin, not by a removable root
collision.

`REDUCTION`: a relative interpolation proof of RLI-2 must produce a new
arithmetic fibre gain and a uniform spectral margin; this is exactly the
missing APR input in analytic form.

`OPEN`: find a new determinant family with `varpi>1` on the selected fibre,
or construct APR before attempting interpolation amplification.

