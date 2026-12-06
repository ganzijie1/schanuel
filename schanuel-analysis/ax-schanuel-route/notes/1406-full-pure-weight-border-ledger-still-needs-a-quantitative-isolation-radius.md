# The full pure-weight border ledger still needs a quantitative isolation radius

## 1. The question left open by Note 1403

Put `k=n+1` and

\[
 N_D={D+k\choose k},\qquad
 B_D={D+k\choose k-1}={k\over D+1}N_D.                 \tag{1.1}
\]

Thus `N_D asymp D^(n+1)` and the complete simplex border has
`B_D asymp D^n` elements. Note 1403 counted only the factorial price of
extracting one coefficient from each balanced pure-weight polynomial. This
note audits three additional prices needed before the border can enter an
arithmetic independence criterion:

1. the **primitive coefficient height**, rather than only `log((cD)!)`;
2. the cost of selecting a square local subsystem and certifying that the
   selection is good;
3. the boundary norm and radius required by multidimensional Rouche and by
   Philippon.

The conclusion is sharp. A single shared determinant aggregation is still
compatible with `O(N_D log D)`. Repeating a border-sized aggregation `B_D`
times is not. Even the optimal height ledger does not by itself produce the
quantitative isolation radius.

## 2. Primitive height is an extra hypothesis

Write the balanced border relations as

\[
 P_{\beta,D}\in {\cal O}_K[X_1,\ldots,X_s],\qquad
 \beta\in\partial\mathcal O_D,\qquad
 \deg P_{\beta,D}\le cD.                              \tag{2.1}
\]

Let `h_D` be the maximum logarithmic projective height of their primitive
coefficient vectors. For a fixed number `s` of variables, passage to the
logarithmic coefficient `l^1` height adds at most
`log binom(cD+s,s)=O(log D)`; this support entropy is included below.
Coefficient extraction from a degree-`cD` polynomial
accounts for at most

\[
                         \log((cD)!)=O(D\log D),         \tag{2.2}
\]

but this is only one summand of `h_D`. If the unextracted coefficients have
height `u_D`, there are `T_D` contributing terms, and denominator clearing
costs `q_D`, the elementary bound has the form

\[
 h_D\ \le\ u_D+\log T_D+q_D+O(D\log D).                \tag{2.3}
\]

Degree `O(D)` alone gives no bound on the first three terms. Consequently
the estimate in Note 1403 must be read with the explicit additional
hypothesis

\[
                         h_D=O(D\log D).                 \tag{2.4}
\]

Under (2.4), storing the entire primitive border costs

\[
 H_{\partial,D}\ \le\ B_D\bigl(h_D+O(\log B_D)\bigr)
                    =O(N_D\log D).                      \tag{2.5}
\]

Here (2.5) is a total construction ledger. Philippon's generator parameter
`sigma_D` is instead a maximum generator height; it should not automatically
be replaced by the sum in (2.5).

## 3. Selecting several equations and the determinant fork

Suppose the local spatial dimension is `m`, and form a square reduction

\[
 G_i=\sum_{\beta\in\partial\mathcal O_D}
          a_{i\beta}P_{\beta,D},\qquad 1\le i\le m.      \tag{3.1}
\]

If `h(a_{i\beta})\le a_D`, then the usual height inequality gives

\[
 h(G_i)\le h_D+a_D+\log B_D+O(1),\qquad
 \deg G_i\le cD.                                       \tag{3.2}
\]

Thus a fixed number of linear combinations does **not** pay `B_D h_D` per
generator. If a quantitative avoidance lemma supplies a good matrix with
`a_D=O(log B_D)`, then

\[
                         \sigma_D=O(D\log D),\qquad
                         \delta_D=O(D).                  \tag{3.3}
\]

Generic existence, however, is not a height estimate. One must exhibit a
nonzero bad-locus polynomial or minor and bound both its degree and height.

For an `r` by `r` scalar coefficient determinant whose entries have height
at most `h_D`, or for polynomial entries measured in coefficient `l^1`
height, the Leibniz expansion gives

\[
 h(\det M)\le r\bigl(h_D+\log r+O(\log D)\bigr).        \tag{3.4}
\]

Taking `r=B_D` and using (2.4) gives

\[
 h(\det M)=O(B_DD\log D)=O(N_D\log D).                 \tag{3.5}
\]

So **one shared border-sized selection determinant** is not a missing
power of `D`; it lives on the same scale as (2.5). There are two important
qualifications.

* If one constructs `B_D` independent border-sized determinants, their
  total height ledger becomes
  `O(B_D N_D log D)=O(D^(2n+1) log D)`.
* If the determinant is itself used as a polynomial auxiliary and its
  entries have variable degree `O(D)`, its naive degree is
  `O(B_DD)=O(N_D)`. The linear-degree claim survives only when triangularity
  makes the determinant a scalar certificate, or when a one-pivot
  factorization removes this degree growth.

The same distinction applies to a Macaulay/resultant certificate for the
`m` selected equations. Its matrix size is typically `L_D=O(D^m)` and its
height is

\[
 O\bigl(L_D(\sigma_D+\log L_D)\bigr).                  \tag{3.6}
\]

When `m=n`, (3.3) makes (3.6) again `O(N_D log D)`. This is
affordable only as a shared scalar certificate; it must not be charged once
per border element or confused with the height of every selected generator.

## 4. The radius ledger is independent of the coefficient-count ledger

Let `F_D` be the reference square analytic system and let

\[
 \rho_D=e^{-R_D},\qquad
 \eta_D=\min_{\|z-\theta\|=\rho_D}\|F_D(z)\|,
 \qquad A_D=\max(0,-\log\eta_D).                     \tag{4.1}
\]

Multidimensional Rouche needs

\[
 \sup_{\|z-\theta\|=\rho_D}\|G_D(z)-F_D(z)\|
       <e^{-A_D}.                                       \tag{4.2}
\]

Hence an approximation exponent `S_D` must pay at least `A_D`, while
Philippon additionally requires, in the notation of Note 1388,

\[
 R_{D+1}\le S_D,\qquad
 S_D>C(\sigma_{D+1}+\delta_{D+1})\delta_{D+1}^{d},     \tag{4.3}
\]

where `d` is the alleged transcendence dimension. With (3.3), the second
right-hand side is `O(D^(d+1) log D)`. This numerical match is useful when
`d=n`, but it says nothing about the first inequality or about `A_D`.

None of the number of border equations, their degrees, their primitive
heights, or the local multiplicity by itself bounds `A_D` or `R_D` at the
transcendental centre. The elementary family

\[
                         f_a(z)=z(z-a)                   \tag{4.4}
\]

has a simple zero at the origin for every nonzero `a`, while every isolating
disc has radius less than `|a|`. Its local algebra and multiplicity stay
constant as `a` tends arbitrarily rapidly to zero. The integral family
`Nz^2-z` similarly shows that even in an arithmetic family the radius
exponent can be of the same order as the coefficient height.

An effective algebraic separation theorem can bound a radius for an
algebraic centre and algebraic coefficients, usually after an additional
resultant/Nullstellensatz determinant. Here the relevant reference values
and centre involve the exponential point `theta`; their smallness is not
controlled by the primitive heights of the constant-coefficient
approximants. Applying an algebraic separation bound directly would be a
category error.

## 5. Final audit

The full conclusion is therefore

\[
\boxed{
\begin{array}{l}
h_D=O(D\log D)\text{ plus one shared determinant certificate}\\
\hfill\Longrightarrow\quad H_{\rm algebraic}=O(N_D\log D),\\
\text{but this does not imply }A_D,R_D=O(N_D\log D)
\text{ (or any effective bound).}
\end{array}}                                             \tag{5.1}
\]

To close this part of Gate C one must still prove a **quantitative stable
border lemma** giving, for the same selected subsystem, all of:

1. the primitive bound (2.4);
2. one bounded-height nonzero selection/resultant certificate, not `B_D`
   repeated large determinants;
3. an explicit radius `rho_D=e^{-R_D}` and boundary lower bound
   `eta_D>=e^{-A_D}`;
4. approximation smallness exceeding `A_D`, with `R_D<=S_D` and the
   Philippon surplus (4.3).

Thus `O(N_D log D)` is the correct algebraic aggregation target, not a
completed isolation argument.

## 6. Verification

`tools/check-full-pure-weight-border-ledger.py` verifies the exact
interior/border identity, the primitive-family and single-determinant
scales, the extra factor caused by repeating a border-sized determinant,
the fixed-number linear-combination height, and the shrinking-radius test
families.
