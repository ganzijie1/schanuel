# T4 small-prime variation: reduction to a Hasse-jet residue

Date: 2026-11-27

## 0. Verdict

The ordinary-derivative small-prime problem has a rigorous reduction which
separates the factorial defect from the genuinely confluent endpoint defect.
At each prime, replacing ordinary derivatives by Hasse derivatives changes a
degree-`T` characteristic exponent by a number between `0` and `v_p(A!)`.
Consequently it changes the endpoint marginal by at most `v_p(A!)` in the
unfavourable direction, and the total weighted loss is at most `log(A!)`.

After also removing the known factorial-quotient baseline, the only remaining
quantity is a nonnegative Hasse residue `eta_p`.  Thus the original target is
reduced to

```text
sum_(p<=B) eta_p log p=o(T).
```

The explicit `(A,B,T,p)=(11,8,47,3)` counterexample survives unchanged in the
Hasse system, so this residue is real.  Two useful pointwise bounds on it are
compatible with all exact certificates below, but are not proved here.

```text
ORDINARY_TO_HASSE_CHARACTERISTIC_ERROR:             PROVED
ORDINARY_TO_HASSE_ENDPOINT_ERROR:                   PROVED
SMALLPRIME_REDUCTION_TO_HASSE_RESIDUAL:             PROVED
HASSE_LARGE_PRIME_RESIDUE_VANISHING:                PROVED
HASSE_SHALLOW_RESIDUE_TREE_STABILITY:                PROVED
HASSE_INITIAL_DERIVATIVE_LOAD_FORMULA:               FALSE
HASSE_RESIDUAL_LOG_DEPTH_BOUND:                     OPEN
HASSE_RESIDUAL_FACTORIAL_BOUND:                     OPEN
SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN
ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. Ordinary and Hasse jet lattices

Fix a prime `p`, a finite node set `E`, and `q=A+1`.  For polynomials of
degree at most `T`, put

```text
L_E^O(T)={f : f^(i)(a) in Z_p, a in E, 0<=i<=A},
L_E^H(T)={f : f^[i](a) in Z_p, a in E, 0<=i<=A},       (1.1)
```

where `f^[i]` is the `i`-th Hasse derivative.  Since

```text
f^(i)=i! f^[i],                                      (1.2)
```

one has the lattice sandwich

```text
A! L_E^O(T) subset L_E^H(T) subset L_E^O(T).          (1.3)
```

This uses one scalar `A!`; it is not a product of `A+1` independent column
losses.

Let `C_E^*(T)` be the fractional `Z_p`-ideal of leading coefficients of
degree-at-most-`T` polynomials in `L_E^*(T)`, and write

```text
C_E^*(T)=p^(-alpha_E^*(T)) Z_p,  *=O,H.              (1.4)
```

The determinantal-divisor/dual-lattice identity in the counterexample audit
identifies `alpha_E^O(T)` with the adjacent determinantal exponent.  The same
Smith argument applies verbatim to the Hasse matrix.  Taking leading
coefficients in (1.3) gives

```text
0 <= epsilon_E(T)
   :=alpha_E^O(T)-alpha_E^H(T)
   <=v_p(A!).                                        (1.5)
```

If `p>A`, every `i!`, `0<=i<=A`, is a unit, so the two lattices and their
characteristic sequences are equal:

```text
p>A ==> epsilon_E(T)=0.                              (1.6)
```

This is the precise ordinary-versus-Hasse partition.  Bhargava's
`r`-removed ordering theorem concerns all mixed divided differences and must
not be identified with (1.1), which imposes only same-node Hasse jets.

## 2. Endpoint marginals

Use the old and augmented node sets

```text
E_-={0,...,B-1},  E_+={0,...,B}.                     (2.1)
```

Define

```text
g_p^*(T)=alpha_(E_-)^*(T)-alpha_(E_+)^*(T), *=O,H.  (2.2)
```

Adding a node shrinks the jet lattice, hence its leading-coefficient ideal;
therefore both endpoint gains are nonnegative.  Equation (1.5) yields the
exact decomposition

```text
g_p^O(T)=g_p^H(T)
          +epsilon_(E_-)(T)-epsilon_(E_+)(T),        (2.3)
```

and hence

```text
g_p^O(T) <= g_p^H(T)+v_p(A!).                        (2.4)
```

The ordinary gain is exactly `v_p(gamma_T)` in the origin-content audit.
After weighting and summing over `p<=B`, (2.4) gives

```text
sum_(p<=B) v_p(gamma_T) log p
 <= sum_(p<=B) g_p^H(T) log p + log(A!).             (2.5)
```

At the active scales

```text
A asymp N^(6/5), B asymp N^(3/5), T asymp N^(27/20), (2.6)
```

Stirling's elementary upper bound gives

```text
log(A!)=O(A log A)=o(T).                             (2.7)
```

Thus all factorial loss caused specifically by ordinary derivatives is now
subcritical.

## 3. Removing the already controlled baseline

Put

```text
r=floor(T/B),  s=floor(T/(B+1)),
b_p=v_p(r!/s!),
eta_p=max(0,g_p^H(T)-b_p).                           (3.1)
```

Then `g_p^H(T)<=b_p+eta_p`, so (2.5) implies

```text
sum_(p<=B) v_p(gamma_T) log p
 <= log(r!/s!)+log(A!)+sum_(p<=B) eta_p log p.       (3.2)
```

The first term is at most

```text
(T/[B(B+1)]+1) log T=o(T),                           (3.3)
```

by the large-prime origin-content audit; the second is `o(T)` by (2.7).
Consequently the exact remaining gate is

```text
HasseResidualSubcritical:
  sum_(p<=B) eta_p log p=o(T).                       (3.4)
```

This is strictly sharper than asking again for the full ordinary-derivative
estimate: it removes both the known factorial quotient and the complete
ordinary/Hasse conversion cost.

For `p>B`, use Hasse columns

```text
binom(n,i) j^(n-i).                                  (3.5)
```

In the prefix-compatible confluent Newton basis, the diagonal is a product
of node differences, with no ordinary `i!` factor.  Since all nonzero node
differences are `p`-units, a leading prefix minor is a `p`-unit.  Hence every
Hasse determinantal divisor and characteristic exponent is a `p`-unit at
`p>B`, and

```text
p>B ==> g_p^H(T)=eta_p=0.                            (3.6)
```

Thus (3.4) has exactly the correct small-prime support.

## 4. The residue is nonzero

For the certified counterexample

```text
(A,B,T,p)=(11,8,47,3), r=s=5, b_3=0,                (4.1)
```

the Hasse determinantal valuations are

```text
                         rank 47   rank 48
E_-={0,...,7}:              37        43
E_+={0,...,8}:              37        42.            (4.2)
```

Therefore

```text
g_3^H(47)=(43-37)-(42-37)=1,
eta_3=1.                                             (4.3)
```

The ordinary values are `144,154,144,153` in the same order and give the
same endpoint gain.  Hence the failure is not created by replacing Hasse
derivatives by ordinary derivatives.

## 5. Exact null-ideal reformulation

For `e>=1`, define the Hasse null ideal

```text
I_(E,q)(e)=intersection_(a in E) (p^e,(x-a)^q)
            subset Z_p[x],                           (5.1)
```

and let `d_(E,q)(e)` be the least degree of a monic polynomial in this
ideal.  The Taylor identity over `Z_p` gives

```text
g in I_(E,q)(e)
 iff g^[i](a)=0 mod p^e for a in E, 0<=i<q.          (5.2)
```

Using a filtration-adapted Hermite basis of `L_E^H(T)` (the characteristic
exponents are nondecreasing because this ring is closed under multiplication
by `x`), clearing the leading coefficient of an extremal element gives an
integral monic numerator.  Conversely, division of a monic member of (5.1)
by `p^e` gives an element of the Hasse lattice.  This proves the exact
inverse-threshold relation

```text
alpha_E^H(T)>=e iff d_(E,q)(e)<=T.                   (5.3)
```

Thus `g_p^H(T)` is the horizontal separation, at degree `T`, between the
two inverse staircases obtained from

```text
I_(E_+,q)(e)=I_(E_-,q)(e) intersect (p^e,(x-B)^q).  (5.4)
```

This is the correct residue-tree object: it is an intersection of local
null ideals over `Z/p^e Z`, so arbitrary derivative-order/Schur improvement
is already included.  A proof of the desired logarithmic bound can
equivalently bound how far (5.4) moves the monic-degree threshold at a fixed
degree.

There is a genuine shallow-level stability theorem.  Let

```text
ell_p(B)=floor(log_p B).                              (5.5)
```

For `1<=e<=ell_p(B)`, the old set contains the node `B-p^e`.  The Hasse
translation identity

```text
g^[i](B)=sum_(j>=i) binom(j,i) p^(e(j-i))
                         g^[j](B-p^e)                (5.6)
```

shows modulo `p^e` that every term with `j>i` vanishes, while the `j=i`
term is zero whenever the old `q`-jet condition holds.  Therefore

```text
I_(E_-,q)(e)=I_(E_+,q)(e),  1<=e<=ell_p(B).          (5.7)
```

In particular,

```text
alpha_(E_-)^H(T)<=ell_p(B) ==> g_p^H(T)=0.           (5.8)
```

Any nonzero Hasse endpoint gain is thus forced into residue-tree levels
strictly deeper than the largest complete `p`-power already visible in the
interval.  This proves a nontrivial `B/p^e` partition, though it does not yet
bound how many deeper levels can contribute.

For example, at `(q,E,p)=(6,{0,...,5},2)`,

```text
G(x)=(x(x-1))^6                                     (5.9)
```

is monic of degree `12`, and every Hasse jet of order below `6` at every
node in `E` is divisible by `4`; one of these jets has valuation exactly
`2`.  Reduction modulo `2` shows why degree `12` is the first possible
degree: a null polynomial must be divisible by both `x^6` and `(x-1)^6`
in `F_2[x]`.  The exact Smith exponent is
`alpha_E^H(12)=2`, in agreement with (5.3).

## 6. Two sufficient pointwise targets

Either of the following would close (3.4):

```text
eta_p <= ceil(log_p(max(2,T))),                      (6.1)
```

or the weaker-in-shape but still subcritical bound

```text
eta_p <= v_p(A!).                                    (6.2)
```

Indeed, (6.1) gives

```text
sum_(p<=B) eta_p log p
 <= pi(B) log T + theta(B)
 =O(B log T/log B+B)=o(T).                           (6.3)
```

using the standard Chebyshev bounds.  Bound (6.2) gives at most `log(A!)`,
also `o(T)`.

Neither (6.1) nor (6.2) follows merely from Smith interlacing: interlacing
controls a fixed matrix after adding rows or columns, while here the
quantity is a difference of two degree-filtration marginals.  Nor does an
`r`-removed `p`-ordering apply directly, because it controls mixed divided
differences, a strictly different lattice.

There is a second concrete obstruction to a naive residue tree.  If one
restricts a Hasse minor to initial derivative segments of lengths
`m_0,...,m_B`, its confluent Vandermonde valuation is

```text
lambda_p(m)=sum_(0<=i<j<=B) m_i m_j v_p(j-i),
0<=m_i<=q, sum_i m_i=k.                              (6.4)
```

It is tempting to identify `v_p Delta_H(k)` with the minimum of (6.4).
This is false.  At

```text
(A,B,k,p)=(5,5,13,2),                                (6.5)
```

the exact values are

```text
v_2 Delta_H(13)=2,
min lambda_2(m)=6,
one minimizing load is (0,0,0,1,6,6).                (6.6)
```

Arbitrary derivative-order minors, equivalently their Schur factors, improve
the valuation by four powers of `2`.  Thus a valid valuated-matroid model must
retain derivative-order partitions/Schur data in addition to residue-class
loads.  The capacity-`q` residue tree alone is not the missing proof.

Exact tests give the following positive Hasse/ordinary residue examples,
all compatible with both targets:

```text
(A,B,T,p)=(11,8,47,3), (13,8,56,3),
            (14,8,56,3), (14,9,63,3),
```

The first three have `eta_p=1`, whereas `(14,9,63,3)` has `eta_3=2`.
Thus even the tempting bound `eta_p<=1` is false.  These tests are
falsification evidence only.  The next theorem needed is a
residue-tree/valuated-matroid exchange bound on the add-one-node Hasse
marginal, not another assertion that the marginal vanishes.

## 7. Reproduction and references

Run:

```powershell
python computations/check_t4_smallprime_hasse_residual_reduction.py
```

The checker verifies the matrix conversion, the characteristic-ideal error
on exact Smith data, the Hasse counterexample, the selected residue examples,
and the stated asymptotic exponent inequalities.  It performs no unbounded
parameter scan.

Background used to delimit, rather than overextend, the ordering machinery:

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9.
- L. Klingler and Y. Villanueva, *Rings of integer-valued polynomials and
  derivatives on finite sets*, Arch. Math. 100 (2013), 245--255,
  https://doi.org/10.1007/s00013-013-0495-2.
