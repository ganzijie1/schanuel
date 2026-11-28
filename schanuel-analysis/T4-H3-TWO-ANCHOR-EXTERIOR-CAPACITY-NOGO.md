# Two-anchor exterior-capacity no-go

Date: 2026-11-28

## 0. Verdict

The smallest determinant Hermite--Pade enlargement does not cancel the
scalar logarithmic-potential cost.  For the natural confluent anchor pair

\[
                         e^{sz},\qquad ze^{sz},       \tag{0.1}
\]

the two dual polynomials `P,xP` have anchor determinant exactly `P(s)^2`.
Every sampled `2 by 2` Hermite-jet minor is bounded by a polynomial factor
times the square of the corresponding scalar jet bound.  Cauchy--Binet
then forces a coefficient minor of exponential size.  Taking the square
root needed to recover coefficient height returns exactly the scalar
potential exponent.

Applied to the full-square multiplicity witness, every rational two-anchor
matrix relation has

\[
                 \log H\geq {1\over10}s^2-O(s\log s). \tag{0.2}
\]

Thus the first exterior power neither removes nor halves the scalar
`G(c)` obstruction at coefficient-height level.  A cancellation can occur
only by making the anchor wedge nearly singular; that loses the same gain
through its small singular value.

```text
TWO_ANCHOR_EXACT_DUAL_PAIRING:                       PROVED
COMMON_SCALAR_POTENTIAL_CANCELLATION:                FALSE
EXTERIOR_GAP:                                        TWICE_SCALAR_GAP
COEFFICIENT_HEIGHT_GAP:                              SCALAR_GAP
FULL_SQUARE_TWO_ANCHOR_LOWER_BOUND_RATE:             >= 1/10
NUMERICAL_LARGE_SCALE_INPUT:                         NONE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The minimal matrix Hermite--Pade model

Let the sampled columns be

\[
 f_{j,r}(z)=z^re^{jz},\qquad 0\leq j,r<s,
\]

and put `M=s^2`.  Consider two simultaneous contact relations

\[
 (e^{sz},ze^{sz})+(f_{j,r})_{j,r}X=O(z^N),           \tag{1.1}
\]

where `X` is an `M by 2` rational matrix and the equality means contact
through order `N-1` in each column.  Define

\[
 H(X)=\max_{u,k}|X_{u,k}|.
\]

For every polynomial `Q` of degree below `N`, Taylor duality gives

\[
 (Q(s),Q'(s))+\bigl(Q^{(r)}(j)\bigr)_{j,r}X=0.       \tag{1.2}
\]

Take two such polynomials `P,Q`, and write

\[
 A(P,Q)=
 \begin{pmatrix}P(s)&P'(s)\\Q(s)&Q'(s)\end{pmatrix},
 \qquad
 B(P,Q)_u=
 \binom{L_uP}{L_uQ},\quad L_{j,r}P=P^{(r)}(j).
\]

Then

\[
                         A(P,Q)+B(P,Q)X=0.            \tag{1.3}
\]

Taking determinants and using Cauchy--Binet gives the exact exterior dual
pairing

\[
 \det A(P,Q)=
 \sum_{u<v}\det B(P,Q)_{u,v}\det X_{u,v}.            \tag{1.4}
\]

No norm estimate has yet been used.

The corresponding two-capacity functional is

\[
 \Gamma_2(P,Q)=\log|\det A(P,Q)|-
        \log\max_{u<v}|\det B(P,Q)_{u,v}|.            \tag{1.5}
\]

Equation (1.4) implies directly

\[
 \log H(X)\geq {1\over2}\Gamma_2(P,Q)-O(\log M).     \tag{1.6}
\]

The factor `1/2` is intrinsic: exterior coordinates are quadratic in the
entries of `X`.  Thus cancellation relevant to entry height would require
`Gamma_2` to exceed twice the scalar capacity, not merely equal it.

## 2. The pair `P,xP`

Assume `deg P<N-1`, so both `P` and `xP` are legal dual polynomials.  At
the confluent anchor,

\[
 A(P,xP)=
 \begin{pmatrix}
 P(s)&P'(s)\\
 sP(s)&P(s)+sP'(s)
 \end{pmatrix},qquad
                    \det A(P,xP)=P(s)^2.             \tag{2.1}
\]

For a sampled jet `u=(j,r)`, the product rule is

\[
 L_{j,r}(xP)=jP^{(r)}(j)+rP^{(r-1)}(j),              \tag{2.2}
\]

with the second summand absent for `r=0`.  Hence if

\[
 |P^{(r)}(j)|\leq\epsilon |P(s)|
 \quad(0\leq j,r<s),                                 \tag{2.3}
\]

then every entry in the second row of `B(P,xP)` is at most
`2s epsilon |P(s)|`, while every entry in the first is at most
`epsilon |P(s)|`.  Hadamard, or direct expansion, gives

\[
 \max_{u<v}|\det B(P,xP)_{u,v}|
       \leq4s\epsilon^2|P(s)|^2.                     \tag{2.4}
\]

There are fewer than `M^2/2` terms in (1.4).  Therefore

\[
 \max_{u<v}|\det X_{u,v}|
       \geq {1\over2sM^2\epsilon^2}.                 \tag{2.5}
\]

On the other hand every `2 by 2` minor of `X` is at most `2H(X)^2`.
Consequently

\[
                 H(X)\geq {1\over2M\sqrt{s}\epsilon}. \tag{2.6}
\]

If `epsilon=exp(-G s^2+O(s log s))`, then

\[
                   \log H(X)\geq Gs^2-O(s\log s).   \tag{2.7}
\]

The exterior logarithmic gap is `2G`, but conversion from a determinant
to entry height divides it by two.  The scalar rate `G` survives unchanged.
In the notation (1.5), this construction has

\[
                         \Gamma_2(P,xP)
             \geq2Gs^2-O(s\log s),                  \tag{2.8}
\]

which is exactly the separable value, not an exterior bonus.

## 3. Common-factor and separated-anchor forms

For ordinary point evaluations at two locations `a,b`, one has the exact
factorization

\[
 \det\begin{pmatrix}
 P(a)&P(b)\\aP(a)&bP(b)
 \end{pmatrix}
                  =(b-a)P(a)P(b).                    \tag{3.1}
\]

More generally, if two dual functions have a common scalar factor `R`,
then every two-point wedge contains `R(a)R(b)`.  Its logarithmic potential
is the **sum** of the two scalar potentials.  It does not cancel in the
wedge.  A Vandermonde or confluent-Wronskian factor contributes only
`O(s log s)` in the present scaling unless the anchors approach each other
exponentially fast.

For Hermite jets, (2.2) replaces exact pointwise factorization; the extra
terms are polynomial in `s` and hence have the same `O(s log s)` status.

## 4. Singular-value interpretation

Whenever the anchor matrix `A` is invertible, normalize (1.3) to

\[
                         I_2+TX=0,qquad T=A^{-1}B.   \tag{4.1}
\]

Thus

\[
 1=\sigma_{\min}(I_2)
   \leq\|T\|_2\|X\|_2,qquad
 H(X)\geq {1\over\sqrt{2M}\,\|T\|_2}.              \tag{4.2}
\]

On the exterior square,

\[
 1=|\det(TX)|
 \leq\|\mathop{\bigwedge}^2T\|_2
       \|\mathop{\bigwedge}^2X\|_2.                \tag{4.3}
\]

The two singular ratios multiply in (4.3), but a bound on matrix entries
takes their geometric mean.  If a proposed determinant cancellation makes
the two anchor rows almost parallel, `sigma_min(A)` becomes small and
`A^{-1}` in (4.1) pays exactly for that cancellation.  Hadamard's inequality

\[
                         |\det A|\leq\|A_1\|_2\|A_2\|_2
\]

expresses the same no-gain statement before normalization.

This is a theorem for the minimal two-anchor model.  It does not exclude a
higher-rank construction with genuinely different root densities and a
new arithmetic primitive-content gain; it does exclude merely placing two
copies of the same scalar potential into a determinant.

## 5. Application to the full square

Use the strict density from
`T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md`.  The preceding
one-anchor audit used a degree-`N-1` multiplicity polynomial.  For the pair
`P,xP`, lower its degree by one more unit:

- for `s=2n`, give one middle selected site multiplicity `s-2` and the
  other `n-1` selected sites multiplicity `s`;
- for `s=2n+1`, give `n` selected sites multiplicity `s` and one additional
  middle site multiplicity `n-2`.

In both cases

\[
                         \deg P=N-2.                 \tag{5.1}
\]

The altered local multiplicity changes the endpoint-to-middle logarithmic
ratio by only `O(s log s)`.  The proved potential gap therefore gives

\[
 \max_{j,r<s}{|P^{(r)}(j)|\over|P(s)|}
       \leq\exp\{-s^2/10+O(s\log s)\}.               \tag{5.2}
\]

Substitution in (2.6) proves (0.2).  This lower bound is rational; no
integrality or finite-place content assumption is needed.

## 6. Scope

The result rules out the following proposed escape:

```text
take two copies of the scalar HP relation;
form their determinant/exterior pairing;
expect the common G(c) term to cancel;
recover small entries from a small determinant.
```

What remains logically possible is a nonseparable matrix construction in
which the two rows have distinct capacities, the anchor matrix stays
uniformly conditioned, and a primitive determinantal divisor removes an
Archimedean cost.  Such a construction needs a new arithmetic input; it is
not supplied by exteriorization alone.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_two_anchor_exterior_capacity.py
```

The checker verifies the parity-dependent degree `N-2`, the exact product
rule and anchor determinant, Cauchy--Binet over exact integers, and the
elementary minor/height inequalities.  It performs no large lattice or
floating-point computation.
