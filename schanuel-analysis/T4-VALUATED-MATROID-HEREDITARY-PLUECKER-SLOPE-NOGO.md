# Valuated matroids do not upgrade average Smith content to hereditary quotient slopes

## 0. Verdict

The maximal-minor valuations of an integral jet matrix do define a representable
valuated matroid.  This observation is useful organizationally, but none of the
following properties is strong enough to turn an average Smith-content estimate
into a bound for every terminal primitive quotient:

1. valuated basis exchange or tropical Pluecker relations;
2. representability as an arithmetic matroid;
3. Lorentzianity, stability, or ultra-log-concavity of the basis polynomial;
4. matroid Hodge theory for the underlying (unvaluated) matroid.

The obstruction is the modular reweighting freedom

\[
 w(B)\longmapsto w(B)+\sum_{e\in B}a_e.
\]

It preserves valuated exchange and is realized by rescaling individual columns.
It can leave the minimum maximal-minor valuation, hence the average Smith content,
fixed while making one hereditary terminal marginal arbitrarily large.

The correct extra datum is therefore not another global log-concavity statement.
It is a **gauge-fixed hereditary forced-basis marginal**, defined below.  This is
a computable necessary diagnostic for the proposed primitive-Pluecker slope
bridge; it is not yet a proof of the required archimedean last-minimum bound.

## 1. What the existing theories really control

For a rank-`r` matrix over a discretely valued field, put

\[
 w(B)=v_p(\det A_B)
\]

for every nonsingular `r`-subset `B`.  The nonarchimedean Pluecker relations make
`w` a representable valuated matroid.  Dress--Wenzel's theory axiomatizes this
basis-exchange structure.  It constrains relative basis weights, but it is
invariant under adding an arbitrary modular element weight.

For an integral representation, the multiplicities given by lattice indices (or
gcds of appropriate minors) form a representable arithmetic matroid.  The
arithmetic axioms and arithmetic Tutte positivity likewise permit arbitrary
elementwise integral rescaling.

Adiprasito--Huh--Katz Hodge theory proves log-concavity statements attached to
the underlying matroid.  Consequently it is completely insensitive to changing
the valuations while retaining the same parallel classes.  Branden--Huh
Lorentzian theory is sensitive to positive coefficients and gives powerful
aggregate log-concavity, but the explicit family below remains Lorentzian for
arbitrarily uneven terminal weights.

Thus all four theories can be used after a hereditary slope estimate has been
obtained, for example to count or average good bases.  None supplies that
worst-case estimate by itself.

## 2. General modular-reweighting obstruction

### Proposition 2.1

Let `w` be a valuated matroid on ground set `E`, and let `(a_e)_{e in E}` be
arbitrary real numbers.  Then

\[
 w_a(B)=w(B)+\sum_{e\in B}a_e
\]

is again a valuated matroid with the same underlying matroid.

**Proof.** In every symmetric basis exchange, replacing `e` by `f` adds
`-a_e+a_f` to the first exchanged basis and `-a_f+a_e` to the second.  Their sum
is unchanged.  Hence every valuated exchange inequality remains valid.  Over a
valued field, multiplying column `e` by an element of valuation `a_e` realizes
this operation whenever the values lie in the value group.  QED.

This already rules out any theorem of the form

> valuated exchange + a bound on `min_B w(B)/r` implies a uniform bound on all
> forced contractions or terminal quotients.

The hypothesis is unchanged, or can be held fixed, while a selected modular
weight tends to infinity.

## 3. A simultaneous integer, arithmetic, and Lorentzian counterexample

Fix integers `r >= 1`, `L >= 0`, and `a_i >= 0`.  Let `e_i` be the standard basis
of `Z^r`, and form the `r x 2r` matrix

\[
 A(L,a)=
 [2^L e_1,2^{L+a_1}e_1\mid\cdots\mid
  2^L e_r,2^{L+a_r}e_r].
\]

Its matroid is the direct sum of `r` rank-one two-element parallel classes.  A
basis chooses one column from each pair.  If `H(B)` is the set of pairs in which
the high column is chosen, then

\[
 v_2(\det A_B)=rL+\sum_{i\in H(B)}a_i.                 \tag{3.1}
\]

Consequences:

* Every basis exchange has equality after the corresponding paired swap.
* The gcd of all maximal minors has valuation `rL`; the Smith normal form has
  `r` nonzero invariant factors all equal to `2^L`.  The average Smith content
  is exactly `L`, independently of `max_i a_i`.
* The integral kernel is the direct sum of the primitive pair relations
  `(-2^{a_i},1)`.  Their sup norms are `2^{a_i}`.  Hence the worst terminal pair
  quotient has primitive cost `2^{max_i a_i}`, unbounded at fixed average Smith
  content.
* The same representation defines an arithmetic matroid, with basis
  multiplicity `2^{rL+sum_{i in H(B)}a_i}`.  Thus representability and all
  arithmetic-matroid axioms coexist with the failure.

The weighted basis polynomial factors as

\[
 F(x,y)=2^{rL}\prod_{i=1}^r(x_i+2^{a_i}y_i).          \tag{3.2}
\]

It is a product of positive linear forms, hence homogeneous stable and
Lorentzian.  On setting all `x_i=1` and all `y_i=t`, one obtains

\[
 \prod_i(1+2^{a_i}t),
\]

whose roots are negative real numbers.  Its Newton-normalized coefficient
sequence is ultra-log-concave for every choice of the arbitrarily large `a_i`.
Therefore Lorentzianity and ultra-log-concavity control aggregate coefficients,
not the largest terminal primitive relation.

Finally, the unvaluated matroid is identical for all `a`.  All conclusions of
ordinary matroid Hodge theory are literally unchanged while the terminal cost
tends to infinity.

## 4. A new checkable invariant: hereditary forced-basis margin

For an extendable independent set `S`, define

\[
 m_w(S)=\min\{w(B): B\text{ a basis and }S\subseteq B\},
 \qquad
 \phi_w(S)=m_w(S)-m_w(\varnothing).
\]

Define the terminal forced-basis margin

\[
 \tau(w)=\max_{S,e}
 \bigl(m_w(S\cup\{e\})-m_w(S)\bigr),                 \tag{4.1}
\]

where `S` and `S union {e}` are extendable.  This is computable by repeated
minimum-weight-basis queries, or directly by minimum valuations of maximal
minors subject to forced columns.  In the family (3.1), forcing the high member
of pair `i` costs `a_i`, and

\[
 \tau(w)=\max_i a_i.
\]

This is exactly the information erased by average Smith content.

There is an essential caveat: `tau(w)` is deliberately gauge-sensitive under
modular element reweighting.  For the actual jet problem the useful object must
be metrized and gauge-fixed.  If `c_e` records the prescribed coefficient/halo
cost of column `e`, a candidate normalized valuation is

\[
 \widehat w(B)=w(B)-\sum_{e\in B}c_e,
\]

with `tau(hat w)` estimated uniformly over all relevant restrictions and
contractions.  The sign and normalization of `c_e` must be derived from the
actual Roy body, not selected ad hoc.  A bound on this normalized hereditary
margin is a plausible p-adic concentration input; it is not alone sufficient
for the archimedean successive-minimum conclusion.

## 5. Consequence for the current jet matrix `J_T`

The earlier lower bound on `v_2(Delta_T)` controls the minimum maximal-minor
valuation, equivalently the base level `m_w(emptyset)`.  The counterexample proves
that it gives no formal control of `tau(w)`, even after adding every matroidal,
arithmetic, Lorentzian, stable, or ultra-log-concave property listed above.

The next valid target is therefore:

1. define the Roy-metric column gauge `c_e` for the actual `J_T`;
2. bound `tau(hat w)` not only for `J_T`, but for every terminal restriction and
   contraction used by the primitive quotient argument;
3. combine that p-adic hereditary concentration with an archimedean lattice
   estimate to control the last minimum.

Lorentzian inequalities may then help turn local bounds into distributional
ones.  They cannot manufacture step 2 from the average Smith content.

## 6. Machine-checkable finite audit

Run:

```powershell
python computations/check_t4_valuated_matroid_hereditary_pluecker_slope_nogo.py
```

The checker verifies (3.1), paired valuated exchange, the gcd of maximal minors,
the primitive kernel relations, ultra-log-concavity, and formula (4.1), all with
exact integer/rational arithmetic.

## 7. Status ledger

```text
VALUATED_MATROID_EXCHANGE_TO_ALL_QUOTIENT: FALSE
ARITHMETIC_MATROID_AXIOMS_TO_ALL_QUOTIENT: FALSE
LORENTZIAN_ULC_TO_ALL_QUOTIENT: FALSE
MATROID_HODGE_TO_ALL_QUOTIENT: FALSE
MODULAR_REWEIGHTING_COUNTEREXAMPLE: PROVED
HEREDITARY_FORCED_BASIS_MARGIN_DEFINED: PROVED
ACTIVE_METRIZED_HEREDITARY_SLOPE: OPEN
SCHANUEL_PROVED: FALSE
```

## References (primary sources)

* A. Dress and W. Wenzel, *Valuated matroids*, Advances in Mathematics 93
  (1992), 214--250, DOI: <https://doi.org/10.1016/0001-8708(92)90028-J>.
* M. D'Adderio and L. Moci, *Arithmetic matroids, the Tutte polynomial and
  toric arrangements*, Advances in Mathematics 232 (2013), 335--367,
  preprint: <https://arxiv.org/abs/1105.3220>.
* K. Adiprasito, J. Huh, and E. Katz, *Hodge theory for combinatorial
  geometries*, Annals of Mathematics 188 (2018), 381--452,
  <https://annals.math.princeton.edu/2018/188-2/p01>.
* P. Branden and J. Huh, *Lorentzian polynomials*, Annals of Mathematics 192
  (2020), 821--891, <https://annals.math.princeton.edu/2020/192-3/p04>.

