# Pure Dirichlet saturates before the Philippon defect factor

## 1. The arithmetic input must have constant coefficients

Let `theta` be the specified complex exponential point and suppose, for a
contradiction, that

\[
k=\operatorname {trdeg}_K K(\theta)                                  \tag{1.1}
\]

is smaller than the expected dimension.  The moving joint auxiliary of
Notes 1379 and 1385 cannot be inserted directly into an arithmetic
independence criterion: after setting `q=p=theta`, its coefficients lie in
`K(theta)`, not in the number field `K`.

The admissible replacement is a polynomial or a finite family

\[
Q_{i,D}\in\mathcal O_K[X_1,\ldots,X_s]                                \tag{1.2}
\]

chosen from a fixed coefficient lattice.  Write

\[
\deg Q_{i,D}\le\delta_D,qquad
h(Q_{i,D})\le\sigma_D,qquad
0<\max_i|Q_{i,D}(\theta)|\le e^{-S_D}.                                \tag{1.3}
\]

Let `R_D` be the exponent of a ball of radius `exp(-R_D)` in which the
common zero set is finite, and put

\[
\tau_D=\sigma_D+\delta_D.                                             \tag{1.4}
\]

These four quantities, not the generic order of a moving kernel section,
are the required interface.

## 2. Philippon's exact acceptance inequality

The specialized form of Philippon's main criterion used in Note 1279 is

\[
S_D^{k+2}\ge C\tau_{D+1}\delta_{D+1}^k
       \bigl(S_D^{k+1}+R_{D+1}^{k+1}\bigr).                            \tag{2.1}


Together with the monotonicity/comparability hypotheses, a convenient
sufficient form is

\[
R_{D+1}\le S_D,qquad
S_D>C'\tau_{D+1}\delta_{D+1}^k.                                      \tag{2.2}

The generators must define a zero-dimensional scheme in the indicated
local ball, and the left inequality in (1.3) is essential.  One small
polynomial with an uncontrolled positive-dimensional zero set is not an
admissible ideal.

This is Theorem 2.11 of Patrice Philippon,
[*Critères pour l'indépendance algébrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0.pdf),
Publ. Math. IHÉS 64 (1986).  Nesterenko's sequence criterion has a different
presentation but shares a decisive extra input: a sequence of integer
polynomials with **two-sided** estimates at the point.  The abstract of his
1983 paper,
[*A sufficient condition for algebraic independence of numbers*](https://www.mathnet.ru/eng/vmumm3515),
states explicitly that the lower estimate is derived from a sequence with
two-sided estimates.  An upper Dirichlet estimate alone does not satisfy
that hypothesis.

## 3. The pure complex Dirichlet ledger

For the chosen jet window of Note 1379, the coefficient-lattice rank and
the number of complex jet conditions are

\[
N_D={D+n+1\choose n+1},qquad
M_T={T+n-1\choose n}.                                                  \tag{3.1}

Choose an integer coefficient vector in a box of radius `Q=exp(sigma)`.
Suppose the operator norm of the jet map contributes `exp(Lambda)`.  There
are `2M_T` real conditions.  The ordinary box partition argument has
exponent

\[
\gamma_{D,T}={N_D\over2M_T}-1,                                       \tag{3.2}


and can guarantee at best the scale

\[
S_D^{\rm Dir}=\gamma_{D,T}\sigma_D-\Lambda_{D,T}+O(1).                \tag{3.3}

Indeed the image lies in a real box of side `exp(Lambda)Q`; subdividing it
into boxes of side `epsilon` requires approximately
`(exp(Lambda)Q/epsilon)^(2M_T)` boxes.  Comparing this with `Q^(N_D)`
coefficient vectors gives exactly (3.2)--(3.3).

This corrects an important mismatch.  The generic `K(V)` kernel only needs
`N_D>M_T`.  Simultaneously approximating complex jets by integer
coefficients needs `N_D>2M_T`.  The largest generic-kernel window therefore
does not even automatically enter the positive Dirichlet range.

## 4. Saturation at the superlinear window

Keep the useful scale

\[
T\asymp D^{1+1/n}.                                                       \tag{4.1}


Then `M_T` is a fixed positive proportion of `N_D`, so

\[
\gamma_{D,T}=O(1).                                                      \tag{4.2}


Assume optimistically that `Lambda=0`, that the auxiliary degree is only
`delta_D asymp D`, and that increasing the coefficient box has no other
height cost.  Equations (3.3) and (2.2) still give

\[
{S_D^{\rm Dir}\over
 (\sigma_D+\delta_D)\delta_D^k}
\le {\gamma_{D,T}\over\delta_D^k}
\longrightarrow0qquad(k\ge1).                                      \tag{4.3}

Making `Q` arbitrarily large cannot remove the factor `delta_D^k`.
Operator growth, denominator clearing, and the need for several independent
generators only worsen (4.3).

To force the volume exponent itself to have size `D^k`, one needs

\[
M_T\ll {N_D\over D^k}.                                                  \tag{4.4}


Using (3.1), condition (4.4) reduces the jet order to

\[
T\ll D^{(n+1-k)/n}=D^{1+(1-k)/n}.                                     \tag{4.5}


For `k=1` this is only linear order `T=O(D)`; for `k>1` it is sublinear
relative to `D`.  Thus pure Dirichlet can buy the Philippon defect factor
only by discarding the superlinear jet gain which motivated Note 1379.

This is a saturation theorem for the **volume argument**, not a universal
lower bound for the special exponential jet matrix.  Extra determinant
structure or analytic factorial decay could beat the generic box count;
calling that improvement "Dirichlet" would hide the new input.

## 5. Nonvanishing and the Nesterenko gate

Dirichlet supplies only

\[
|Q_D(\theta)|\le e^{-S_D}.                                             \tag{5.1}


It does not ensure that the value is nonzero, give a lower bound for it, or
produce a dense sequence with comparable neighbouring parameters.  A
zero estimate saying that a nonzero polynomial is not identically zero on
the leaf does not imply `Q_D(theta) != 0`; the point may be one of its
zeros.  Nor does it lower-bound the first nonzero derivative at the
transcendental point, for the scaling reason in Note 1385.

Therefore the current construction fails both possible interfaces:

1. for Philippon, it lacks strict nonzero small values, a locally finite
   common zero set, and the surplus (2.2);
2. for a Nesterenko sequence, it lacks the required lower value estimate
   and parameter-density control.

## 6. The smallest viable improvement

The next arithmetic object must contain information absent from pure
Dirichlet counting.  A suitable target is a square or exterior-power
interpolation determinant on the fixed `O_K` coefficient lattice, with:

\[
\begin{array}{c|l}
\delta_D&\text{explicit degree after every derivative and denominator clearing},\\
\sigma_D&\text{primitive integral determinant/lattice height},\\
S_D&\text{nonzero analytic remainder with a proved leading term},\\
R_D&\text{quantitative local isolation radius},\\
\text{normality}&\text{a nonzero minor or multiplicity estimate preventing cancellation}.
\end{array}                                                            \tag{6.1}

The Ferrers/Hermite work can contribute the last row by identifying a
leading remainder minor.  Analytic factorial decay must then give a
genuine gain beyond (3.3), and several generators must be assembled into a
locally zero-dimensional ideal.  Only after all five rows share one
parameter can (2.1), or a two-sided Nesterenko estimate, be invoked.

## 7. Verification

Run

```text
python tools/check-dirichlet-philippon-jet-ledger.py
```

The checker computes the exact binomial dimensions, includes the factor two
for complex constraints, evaluates the volume exponent, and verifies that
obtaining a `D^k` exponent forces the reduced window (4.5).
