# The cubical evaluation complex cancels all bulk Vandermonde height

The `M^4` interpolation cost in Note 2361 disappears when evaluation is
placed in its natural two-term difference complex instead of a symmetric
moment form.

## 1. One-axis commuting square

For a base `q`, let
\[
 V_0(q)=(q^{ik})_{1\le i\le M+1,\ 0\le k\le M}      \tag{1}
\]
and
\[
 V_1(q)=(q^{ik})_{1\le i\le M,\ 1\le k\le M}.       \tag{2}
\]
Then forward difference of evaluations gives
\[
 \boxed{\Delta V_0(q)
 =[,0\mid V_1(q)\operatorname{diag}(q^k-1)_{k=1}^M,].} \tag{3}
\]
Consequently
\[
 \boxed{{\det V_0(q)\over\det V_1(q)}
 =\prod_{k=1}^{M}(q^k-1).}                          \tag{4}
\]
The factors in (4) are precisely the order-return/Bockstein factors used in
Notes 2354--2355.

## 2. Two-axis totalization

Tensor the base-2 and base-3 two-term complexes.  The four evaluation maps
are
\[
 V_{00}=V_{2,0}\otimes V_{3,0},\quad
 V_{10}=V_{2,1}\otimes V_{3,0},\quad
 V_{01}=V_{2,0}\otimes V_{3,1},\quad
 V_{11}=V_{2,1}\otimes V_{3,1}.                    \tag{5}
\]
Their determinant-line contribution is the alternating product
\[
 {\det V_{00}\det V_{11}\over
  \det V_{10}\det V_{01}}.                         \tag{6}
\]
Using `det(A tensor B)=det(A)^{rank B}det(B)^{rank A}`, all bulk tensor
exponents cancel and (6) becomes
\[
 \boxed{
 \prod_{k=1}^{M}(2^k-1)
 \prod_{\ell=1}^{N}(3^\ell-1).}                    \tag{7}
\]

The logarithmic height of (7) is only
\[
 {\log2\over2}M^2+{\log3\over2}N^2+O(M+N),         \tag{8}
\]
not `M^4` and not cubic.

## 3. Consequence for the final Hermite--Fitting complex

This provides the correct lattice placement for the companion collisions:

- vertex, horizontal-edge, vertical-edge, and cell evaluation lattices
  occupy the four bidegrees of a cubical complex;
- their Vandermonde indices enter with alternating signs;
- only the axis return factors remain;
- modular collisions of those return factors produce the nilpotent jets.

The resonance multiplication `XY-1` must now be inserted as a morphism of
this bicomplex and its mapping cone totalized.  The decisive test is whether
the promoted second Bocksteins from Note 2361 survive this alternating
cancellation while the only comparison cost is (7).

Checker: `tools/check-note2362-cubical-evaluation-determinant-line.py`.
