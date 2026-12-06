# L=6 refutes the terminal-length first-carry formula

## 1. Exact finite result

For `L=6`, `B=13` and `Q=89`.  The central matrix has 8167 rows, while
the 48 non-top amplitude faces supply

\[
 48B^2=48\cdot169=8112
\]

columns.  Direct reduction modulo the prime `1000003` gives

\[
 \boxed{\operatorname {rank}_{\mathbf F_{1000003}}A_6^{\rm non-top}=8112,}
 \qquad
 \boxed{\dim\ker A_6^{\rm non-top}=0.}                    \tag{1}
\]

Since an 8112-square minor is nonzero modulo `1000003`, the corresponding
integer/rational minor is nonzero.  Thus (1) proves full column rank in
characteristic zero as well; it is not merely a heuristic modular upper
bound.

## 2. The previous candidate is false

Notes 1341 and 1346 recorded the candidate

\[
 d_{4m+r}^{(1)}=
 \bigl(\max(m-1,0),\ m+2,\ m+1,\ m\bigr).                 \tag{2}
\]

At `L=6=4\cdot1+2`, (2) predicts `d_6=2`, whereas (1) proves `d_6=0`.
Therefore (2), and equivalently the terminal-length rule with fixed parity
offsets, is false.

The exact remainder and wall formulas of Note 1346 remain correct.  What
fails is the inference that the unused terminal length `B-rho_L`, adjusted
by a fixed parity offset, survives the earlier-face image.

## 3. Structural consequence

Write the first carry as

\[
 d_L^{(1)}=\dim(E_L/U_L),                                  \tag{3}
\]

where `E_L` is the endpoint-jet space selected by the terminal walls and
`U_L` is the filtered image of the earlier amplitude faces.  At `L=6`, the
two endpoint candidates suggested by (2) both lie in `U_6`; the quotient is
zero.  Thus `U_L` has residue-dependent rank that is not encoded by the wall
support, terminal remainder, or adjacent Casoratian alone.

The exact values at `L=1,2,3,4,6`, together with the two-prime modular value
at `L=5`, are

\[
 (d_1,d_2,d_3,d_4,d_5^{\rm mod},d_6)=(2,1,0,0,3,0).       \tag{4}
\]

It is tempting to guess that growing carries occur only for
`L congruent 1 mod 4`, with `L=2` an initial exception, but (4) is far too
short to assert that, and `d_5=3` itself still needs a characteristic-zero
upper-rank certificate.  No replacement closed formula is claimed here.

## 4. Effect on the singularity route

The Fitting formulation of Notes 1348--1349 survives unchanged.  For
`L=6`, its presentation simply has zero source and local length zero.
What must now be computed uniformly is the filtered circuit homology (3),
not a terminal-wall length:

> **FILTERED CIRCUIT HOMOLOGY.**  Determine the image `U_L` of the sparse
> amplitude-circuit syzygies in the two-parity endpoint space `E_L`, before
> applying the logarithmic deformation.

Only after this quotient is known should the log-power interpolation
determinant propagate its surviving classes.

## 5. Verification

Run

```text
python tools/analyze-first-amplitude-border-birth.py 6
```

The computation constructs the actual `8167 x 8112` Newton matrix and
performs exact arithmetic over `F_1000003`.  It is intentionally excluded
from the default low-degree run because it is substantially more expensive.
