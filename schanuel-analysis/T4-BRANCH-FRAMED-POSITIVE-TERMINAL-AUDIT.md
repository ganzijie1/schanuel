# Minimal branch-framed positive Kummer terminal audit

Date: 2026-11-27

## 1. Verdict

Let

```text
O_c=[Z -> G_m^r],              1 |-> (c_1,...,c_r),
H_c=O_c direct-sum O_c^vee,
n=r+1.
```

After the canonical-duality label-blind no-go, the smallest honest positive
candidate is the real hyperbolic realization of `H_c` together with:

```text
1. selected logarithm branches L=(ell_1,...,ell_r);
2. the labelled integral Betti lattice Lambda_H;
3. a positive involution C_L on Lambda_H tensor R;
4. the metric h_L(x,y)=J(x,C_L y).
```

This candidate exists as a real branch-framed metric.  It does not yet give a
near-tight integral arithmetic terminal.

There is an exact trilemma.

1. The fixed integral involution `C_0=J` gives `h_0=I`.  It is exactly tight
   on the integral lattice, but is independent of every logarithm label and
   is generally not the Hodge-compatible involution of the selected branch.
2. Conjugating the positive structure by the selected branch comparison gives
   a label-sensitive positive metric `G_L`, but its Riesz involution has
   logarithmic/transcendental entries and does not preserve the integral
   lattice.  Its condition number is explicit and unbounded.
3. Whitening `G_L` restores condition one, but the whitening matrix has
   condition number equal to the square root of that of `G_L`; it is
   nonintegral and branch-dependent.  The entire loss is moved into coordinate
   height rather than removed.

Put

```text
t=|2*pi*i|=2*pi,
R^2=sum_i |ell_i|^2,
S=1+t^2+R^2,
lambda_+=(S+sqrt(S^2-4t^2))/2,
lambda_-=(S-sqrt(S^2-4t^2))/2.                         (1.1)
```

Then `lambda_+ lambda_-=t^2`, and the normalized branch Gram has exact
condition number

```text
kappa(G_L)=(lambda_+/t)^2.                              (1.2)
```

Therefore

```text
kappa(G_L) ~ R^4/t^2,                 R -> infinity.    (1.3)
```

For distinct positive integer nodes ordered increasingly,
`c_i>=i+1`, so

```text
R^2 >= sum_(i=1)^r log(i+1)^2 = Theta(r log^2 r),
kappa(G_L)=Omega(r^2 log^4 r).                          (1.4)
```

Changing paths by `ell_i -> ell_i+2*pi*i k_i` changes the Gram quadratically.
For positive real nodes it cannot reduce the real parts `log c_i`, so it does
not remove (1.4).

Finally, the metric does not change the integral return identity:

```text
F_H V_H=pI_(2n),
(Lambda^n F_H)(Lambda^n V_H)=p^n I.                    (1.5)
```

In any positive metric, if `s_i(F_H)` are the metric singular values, those
of `V_H=pF_H^(-1)` are the reversed reciprocals `p/s_i(F_H)`.  No positive
involution converts this exact return into net divisibility.

Thus the strict failure boundary is:

> On the unchanged labelled integral lattice, the natural fixed positive
> structure is tight but label-blind.  The minimal label-sensitive
> branch-conjugated positive structure is not integral and is not uniformly
> near-tight as the logarithm radius grows.  Exact whitening pays at least
> the same condition/height cost, while F/V return remains unchanged.

A branch-framed positive terminal remains a meaningful analytic candidate
only if it includes the additional fields and theorems in section 9.

```text
FIXED_INTEGRAL_POSITIVE_INVOLUTION: EXISTS
FIXED_INTEGRAL_GRAM: IDENTITY
FIXED_INTEGRAL_GRAM_LOG_SENSITIVE: FALSE
BRANCH_CONJUGATED_POSITIVE_INVOLUTION: EXISTS_OVER_REALS
BRANCH_GRAM_LOG_SENSITIVE: TRUE
BRANCH_RIESZ_MAP_PRESERVES_INTEGRAL_LATTICE: GENERICALLY_FALSE
BRANCH_GRAM_CONDITION: (lambda_plus/t)^2
BRANCH_GRAM_ASYMPTOTIC_CONDITION: R^4/t^2
INTEGER_NODE_CONDITION_LOWER_GROWTH: OMEGA(r^2 log^4 r)
WHITENING_CONDITION: lambda_plus/t
WHITENING_INTEGRAL: FALSE_IN_GENERAL
F_V_RETURN_CHANGED_BY_METRIC: FALSE
MIDDLE_EXTERIOR_RETURN: p^(r+1)
UNIFORM_NEAR_TIGHT_FRAME_ON_NATURAL_LABELLED_LATTICE: FALSE
FRAMED_ANALYTIC_CANDIDATE: OPEN_WITH_EXPLICIT_FIELDS
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Realified comparison and positive structures

The complex phase of `tau=2*pi*i` is harmless for singular values.  After
realification and a unitary phase normalization, write

```text
P_L=[1 L]
    [0 tI_r],
Q_L=t P_L^(-T),
P_H=diag(P_L,Q_L),
J=[0 I_n]
  [I_n 0].                                               (2.1)
```

Then

```text
P_H^T J P_H=tJ.                                          (2.2)
```

The fixed integral involution

```text
C_0=J,
C_0^2=I,
h_0=J C_0=I                                              (2.3)
```

is positive and exactly tight in the displayed integral basis.  It only
uses the abstract identification of the two hyperbolic halves.  Since (2.3)
does not contain `P_L`, it cannot distinguish two Kummer points or two branch
lifts.

The minimal branch-conjugated Gram is

```text
G_L=(1/t) P_H^T P_H.                                     (2.4)
```

Equation (2.2) implies

```text
G_L J G_L=J.                                             (2.5)
```

Hence

```text
C_L=J G_L,
C_L^2=I,
J C_L=G_L>0.                                             (2.6)
```

This proves that (2.4) is not an arbitrary Euclidean trick: it is a genuine
positive involution compatible with the real hyperbolic pairing.  It also
makes the limitation exact.  The entries of `G_L` and `C_L` contain
`ell_i/t`, products `ell_i ell_j/t`, and their dual-block counterparts.  For
algebraic nontrivial nodes these are not integral coefficients.  Thus
`C_L` acts on `Lambda_H tensor R`, but does not define an automorphism of
`Lambda_H`.

There are consequently two different senses of “on the same lattice”:

```text
G_L can evaluate every x in Lambda_H:                         YES;
the Riesz map G_L:Lambda_H -> Lambda_H^* is integral:         NO in general.
```

The first is enough for an archimedean Hodge norm.  The second is needed for
an uncharged integral terminal and is precisely what fails.

## 3. Exact spectrum

The `r-1` toric directions orthogonal to `L` give singular value `t` for
`P_L`.  The remaining source/`L` plane has squared singular values
`lambda_+` and `lambda_-` from (1.1).  Thus

```text
Spec(P_L^*P_L)={lambda_+,lambda_-,(t^2)^(r-1)}.          (3.1)
```

Since `Q_L=tP_L^(-T)`, its singular values are the reciprocal partners
multiplied by `t`.  Therefore

```text
Spec(G_L)=
 {lambda_+/t twice, lambda_-/t twice,
  t^(r-1), (1/t)^(r-1)}.                                (3.2)
```

Here exponent notation denotes multiplicity.  Because
`lambda_+ lambda_-=t^2`, (3.2) gives

```text
det G_L=1,
kappa(G_L)=lambda_+/lambda_-=(lambda_+/t)^2.             (3.3)
```

All logarithm dependence is concentrated in the active source/`L` plane,
but this does not make it rank-one harmless: its extreme eigenvalues govern
the condition number of the full frame.

For large `R`,

```text
lambda_+=R^2+O(1),
lambda_-=t^2/R^2+O(R^-4),                               (3.4)
```

which proves (1.3).

## 4. Integer-node lower growth

Suppose the nodes are distinct positive integers and reorder them as
`2<=c_1<...<c_r`.  Then `c_i>=i+1`, hence

```text
R^2=sum log(c_i)^2 >= sum log(i+1)^2.                   (4.1)
```

Integral comparison or Euler--Maclaurin gives

```text
sum_(i=1)^r log(i+1)^2
 =r log^2 r-2r log r+O(r).                              (4.2)
```

Combining (3.3) and (4.2) gives (1.4).  This is separate from the
Vandermonde determinant cost found in the growing-node audit: the latter is
finite/integral interpolation loss, while (4.2) is already an archimedean
conditioning loss in the minimal positive branch metric.

A branch shift

```text
ell_i |-> ell_i+2*pi*i k_i                              (4.3)
```

changes `R^2` and the off-diagonal Gram entries.  For `c_i>1`,
`Re ell_i=log c_i` on every branch, so

```text
|ell_i+2*pi*i k_i|^2 >= log(c_i)^2.                     (4.4)
```

No path choice beats the positive-real lower bound.

## 5. Why whitening does not close the terminal

Let `W_L` satisfy

```text
W_L^* G_L W_L=I.                                        (5.1)
```

Every exact whitening has the form `G_L^(-1/2)U` for an orthogonal/unitary
`U`.  Consequently

```text
kappa(W_L)=sqrt(kappa(G_L))=lambda_+/t
           ~R^2/t.                                      (5.2)
```

Thus whitening makes the output Gram tight by placing the entire distortion
in the input coordinates.  Its coefficients depend on the selected complex
logarithms and are generically transcendental.  It is not a unimodular change
of the integral CommonRoy certificate basis.

The minimum archimedean coordinate charge is already

```text
log kappa(W_L)=log(lambda_+/t)=2 log R-log t+o(1).        (5.3)
```

For the full determinant/resultant assembly, this charge is repeated in the
relevant exterior directions.  Merely reporting the whitened Gram as identity
would omit (5.2)--(5.3).

There is no standard Weil height of `W_L` available from (5.1), because its
entries contain logarithms rather than algebraic numbers.  A valid adelic
terminal would have to replace this with a declared arithmetic model and a
product-formula-compatible height comparison.

## 6. F/V return in the positive metric

The integral operators from the dual-completion audit satisfy

```text
F_H V_H=pI_(2n),                 V_H=pF_H^(-1).          (6.1)
```

Let `S_L=G_L^(1/2)`.  Metric singular values of `F_H` are ordinary singular
values of

```text
B_F=S_L F_H S_L^(-1).                                    (6.2)
```

The returned operator is

```text
B_V=S_L V_H S_L^(-1)=p B_F^(-1).                         (6.3)
```

Therefore, if `s_1>=...>=s_(2n)>0` are singular values of `B_F`, those of
`B_V` are

```text
p/s_(2n),...,p/s_1.                                      (6.4)
```

This is metric-independent conservation, not an estimate.  On the middle
exterior power, (6.1) gives the second identity in (1.5).  A positive
involution can redistribute forward size among directions, but cannot change
the returned scalar or create net p-adic gain.

At bad primes the branch metric is archimedean and supplies no integral local
operator.  The original F/V lattice and monodromy data must still be used;
there is no finite-place `C_L` obtained by substituting complex logarithms.

## 7. Is this merely `P_H^*P_H`?

Yes, for the minimal branch-conjugation construction.  Equations
(2.4)--(2.6) show that the first positive hyperbolic metric obtained from the
selected comparison is exactly the normalized pullback Gram

```text
G_L=(1/t)P_H^*P_H.                                       (7.1)
```

The fact that it comes from a compatible positive involution does not improve
its conditioning.  Its exact spectrum is (3.2).  Calling it a Hodge metric
does not by itself produce a uniform least singular value in the labelled
integral coordinates.

A more elaborate mixed Hodge metric may insert graded positive factors.  If
those factors have uniformly bounded condition, they change (1.2) only by
bounded multiplicative constants and cannot remove (1.3).  If they are
allowed to depend on `L` strongly enough to whiten (7.1), their own condition
and height must be charged as in section 5.

## 8. Strict failure boundary

The following conjunction is impossible for the minimal candidate when
`R` is unbounded:

```text
same labelled integral lattice;
branch/log sensitivity;
positive hyperbolic/Hodge-compatible metric;
uniform near-tight constants;
bounded coordinate height;
uncharged integral F/V return.
```

Removing branch sensitivity permits the fixed tight metric `I`.  Removing
integrality permits `G_L` and its whitening.  Removing uniform near-tightness
permits the raw Hodge Gram.  None of these weakened objects is the required
terminal by itself.

This is not a no-go for every possible framed construction.  It is an exact
failure statement for fixed integral positive involution, natural branch
conjugation, and uncharged whitening, with the return maps already present in
the corpus.

## 9. Minimum fields for a viable near-tight candidate

The smallest surviving record must contain:

```text
integral_owner:
  the labelled lattice Lambda_H and its original common-source summand;

branch_frame:
  explicit ell_i and covariance under ell_i -> ell_i+2*pi*i k_i;

positive_involution:
  C_N on Lambda_H tensor R, with C_N^2=1 and J C_N>0;

certificate_map:
  j_N:C_N^cert -> Lambda_H tensor R from the actual returned CommonRoy
  certificate lattice;

pulled_back_gram:
  j_N^*(J C_N)j_N in the declared integral certificate basis;

near_tight_theorem:
  explicit upper and lower singular bounds after charging every frame change;

frame_change_height:
  an arithmetic/adelic replacement for W_L, including branch dependence and
  finite-place denominators;

finite_integral_model:
  F/V-stable lattices and bad-prime monodromy independent of complex logs;

return_budget:
  the full p^(r+1) middle-exterior return, determinant/Vandermonde costs, and
  the frame-change height;

label_nonvanishing:
  proof that j_N does not land in a label-blind isotropic or contracted sector.
```

The first three fields define a legitimate analytic object.  The remaining
fields are the missing arithmetic terminal theorem.  In particular,
positivity alone does not imply the `near_tight_theorem`.

## 10. Reproduction

Run

```text
python computations/check_t4_branch_framed_positive_terminal.py
```

The low-memory checker verifies:

```text
P_H^T J P_H=tJ;
the fixed tight label-blind involution;
G_L J G_L=J and C_L^2=I;
logarithm dependence of G_L;
the exact condition formula and determinant one;
R^4/t^2 condition growth and whitening cost;
quadratic change under branch shifts;
F_H V_H=pI and the unchanged exterior return.
```
