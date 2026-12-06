# Full Cartier residue packets trade every extra slope for rank or contact

## 1. Verdict

Note 1484 found a real `p^3` Smith gain in the zero-residue
Cartier--Frobenius difference, but that single channel divides jet order by
`p`.  This note restores all residue channels and computes the exact Pareto
frontier between contact, Smith gain, and channel cost.

The outcome is negative for the unweighted full-residue construction.

* The complete Frobenius-defect packet preserves ordinary contact and is
  coefficientwise divisible by `p`, but its normalized full-rank Smith
  slopes are only `1` in every tested case.
* The exceptional slopes `2` and `3` occur only after rank is lost.
* A compression to `k` independent quotient sequences retains at most the
  fraction `k/p` of a one-variable filtered block and `k/p^2` of a
  two-variable block.
* Keeping `T-O(D)` of a terminal window `T~D^2` therefore requires almost
  all `p` or `p^2` channels.  A Fourier change of basis does not remove this
  cost: its determinant pays exactly the corresponding cyclotomic
  discriminant.
* Across different primes, every zero-residue theta step strictly lowers
  polynomial degree.  A degree-`D` vector survives at most `D` such steps.
  The uniformly certified `p^3` mechanism would require more than
  `Omega(D^2/log D)` steps already from `D<p<=2D`, and `Theta(D^2)` from
  all `D<p<=T`.  This does not exclude exceptional higher congruences at
  special primes; no all-prime upper bound of exactly three is asserted.

Thus neither sequential multilevel theta differences nor a bounded-channel
exterior packet can supply the missing factorial content.  A successful
lift must avoid both degree lowering and residue-density loss; in
cohomological language it needs a trace pairing or a geometric correspondence
which identifies the residue channels before compression, rather than a
linear combination after Cartier extraction.

## 2. The full defect packet

In one variable put

\[
 B_p(x)=(1+x)^p-1,
 \qquad \Delta_p h=h(B_p(x))-h(x^p).                     \tag{2.1}
\]

For `0<=rho<p`, define

\[
 C_\rho\left(\sum a_mx^m\right)=\sum_na_{pn+\rho}x^n.  \tag{2.2}
\]

The complete residue packet is

\[
 {\cal R}_p\Delta_p h=(C_0\Delta_ph,\ldots,
                       C_{p-1}\Delta_ph).                \tag{2.3}
\]

Since `B_p(x)=x^p mod p`, every entry of (2.3) is divisible by `p`.
The zero channel is the operator of Note 1484 and, for source degree below
`p`, satisfies the stronger Ljunggren congruence

\[
 C_0\Delta_p\equiv0\pmod {p^3}.                         \tag{2.4}
\]

The two-variable definitions use

\[
 \Delta_p h=h(B_p(x),B_p(y))-h(x^p,y^p),                \tag{2.5}
\]

and the `p^2` operators `C_(rho,sigma)`.  Again every channel is divisible
by `p`, while `(rho,sigma)=(0,0)` is divisible by `p^3` below degree `p`.

Keeping all residues is not the single-channel order loss of Note 1484.
The map

\[
 f\longmapsto(C_0f,\ldots,C_{p-1}f)                     \tag{2.6}
\]

is merely a permutation of the coefficient lattice with a residue label;
the analogous statement holds for `p^2` bivariate channels.  Hence the full
packet remembers the ordinary order of `Delta_p h` exactly.

## 3. A general filtered compression bound

Let `F^T` be the order filtration on one-variable series.  One block of `p`
consecutive ordinary coefficients contributes one coefficient to each of
the `p` residue sequences.  If a fixed integral matrix compresses those
sequences to `k` output sequences, its associated-graded rank on every such
block is at most `k`.  Therefore

\[
 \boxed{\text{retained filtered density}\le {k\over p}.}\tag{3.1}
\]

This does not depend on the coefficients of `Delta_p`; it is a rank theorem
for every residue compression.  In two variables a `p` by `p` residue cell
contains `p^2` coefficients, so

\[
 \boxed{\text{retained filtered density}\le {k\over p^2}.}\tag{3.2}
\]

For a terminal window `T~D^2`, retaining a fixed positive proportion `c`
requires `k>=cp` in one variable and `k>=cp^2` in two.  Retaining all but
`O(D)` ordinary order levels is stronger: it forces

\[
 k\ge p(1-O(D/T))
 \quad\text{or}\quad
 k\ge p^2(1-O(D/T)),                                    \tag{3.3}
\]

respectively (the bivariate count follows by comparing the triangular
coefficient volumes).  Since `p>D` and `T~D^2`, bounded-support or bounded-
rank Pascal combinations cannot meet (3.3).

A scalar combination supported on many residues still has `k=1`; support
size is not output rank.  It remains subject to (3.1), even if cancellation
raises its Smith valuation.

## 4. Exact Pareto fronts

The checker uses the monomial sources `x,...,x^D` and
`x^jy^k`, `1<=j+k<=D`.  It forms every coefficient by

\[
 [x^q]B_p(x)^j=
 \sum_{\ell=0}^j(-1)^{j-\ell}{j\choose\ell}{p\ell\choose q},       \tag{4.1}
\]

so no series truncation or floating-point rank is involved.

### One variable

For `(D,p)=(3,5),(4,5),(4,7)` the complete packet has full source rank and
Smith valuation list

\[
 (1,\ldots,1).                                          \tag{4.2}
\]

Every full-rank coordinate subset, from one suitable nonzero residue through
all `p` residues, has minimum valuation `1` and total exterior valuation
exactly `D`.  Adding channels increases contact density from `1/p` to `1`,
but adds no Smith gain.

The zero channel has rank `D-1`, and all its nonzero slopes are `3`.
The order-two Pascal compression sometimes has slope `2`, but also loses
rank.  Every tested full-rank coordinate, all-ones, alternating, or Pascal
combination has minimum slope `1`.

### Two variables

For `(D,p)=(2,3),(2,5),(3,5)`, the source ranks are `5,5,9`.  The full
`p^2` packets again have exactly that many slopes, all equal to `1`.
Two coordinate channels `(0,1)` and `(1,0)` already give full source rank
in these tests, but retain density only `2/p^2`; their total exterior
valuation is still just the source rank.

Tensor products of all-ones and Pascal rows were also tested.  The only
cases with minimum slope `2` have deficient rank: rank `2` instead of `5`
for `D=2,p=5`, and rank `5` instead of `9` for `D=3,p=5`.  No full-rank
compressed exterior wedge has an extra slope.

These computations do not prove that every coefficient-dependent
compression has this Smith frontier.  Equations (3.1)--(3.3), however,
prove that no bounded number of compressed outputs can retain the required
contact, independently of its Smith behavior.

## 5. Fourier channels pay their determinant back

One might replace coordinate residues by additive characters.  Let

\[
 F_p=(\zeta_p^{rs})_{0\le r,s<p}.                       \tag{5.1}
\]

Since `F_p F_p^*=pI`,

\[
 |\det F_p|=p^{p/2}.                                    \tag{5.2}
\]

For the bivariate transform `F_p tensor F_p`,

\[
 |\det(F_p\otimes F_p)|=p^{p^2}.                        \tag{5.3}
\]

These are exactly the cyclotomic discriminant factors at the finite place.
Thus Fourier coordinates redistribute the same exterior degree; they do not
turn `p` or `p^2` required channels into a bounded-cost packet.  Partial
character rows still obey the rank-density bounds (3.1)--(3.2).

## 6. The cross-prime degree budget kills the uniform `p^3` mechanism

On the polynomial block, every zero-residue operator `Theta_p` of Note 1484
strictly lowers degree.  This remains true when the primes vary.  Hence for
any sequence of primes

\[
 \Theta_{p_r}\cdots\Theta_{p_1}
     \mathbf Q[b,c]_{\le D}=0\qquad(r>D).                \tag{6.1}
\]

One step supplies the uniform `p^3` content established in Note 1484.
If the argument uses only this certified content, cancellation of the
`p`-part of a Hasse denominator `T!` requires

\[
 r_p\ge\left\lceil{v_p(T!)\over3}\right\rceil.          \tag{6.2}
\]

For `T asymp D^2` and `D<p<=2D`, Legendre's formula gives
`v_p(T!)>=floor(T/(2D))=Omega(D)`.  The prime number theorem gives
`pi(2D)-pi(D)=Theta(D/log D)`, and therefore

\[
 \sum_{D<p\le2D}r_p=\Omega(D^2/\log D)>D.               \tag{6.3}
\]

Already this contradicts (6.1).  Using all primes `D<p<=T` and Mertens'
prime reciprocal estimate gives the sharper ledger

\[
 \sum_{D<p\le T}r_p
 \ge {T\over3}\sum_{D<p\le T}{1\over p}+O(T/\log D)
 =\Theta(T)=\Theta(D^2),                                \tag{6.4}
\]

because `log log(D^2)-log log D -> log 2`.

Thus arbitrary ordering, changing the prime at every level, and mixing
different fixed-prime theta towers do not make the uniform three-slope
certificate sufficient.  A multi-residue exterior construction can only
parallelize these steps, at the channel costs quantified in Section 3.

This conclusion has an important scope qualification.  Ljunggren gives
`v_p>=3`, not an all-prime upper bound `v_p<=3`; Wolstenholme-type exceptional
congruences can raise individual valuations.  The computations in Section 4
give exact valuation three throughout their finite range, but do not prove
that exceptional primes cannot contribute.  The strict unconditional no-go
in this note is instead the filtered density theorem (3.1)--(3.3): any
bounded-channel compression loses the required contact regardless of how
large its exceptional Smith slopes are.

## 7. Consequence for the next construction

The remaining possibility cannot be another post-Cartier linear
compression.  It must provide a correspondence with all three properties:

1. it identifies `Omega(p)` one-variable or `Omega(p^2)` two-variable
   residues through geometry before the coefficient filtration is split;
2. its trace pairing is a unit after the cyclotomic discriminant is included;
3. it does not strictly lower the degree filtration at every positive-slope
   step.

A natural next object is a finite-flat theta correspondence equipped with
its trace-dual lattice, not a character sum alone.  The trace-dual condition
is essential: without it, the discriminant in (5.2)--(5.3) simply returns
the apparent large-prime content through the product formula.

## 8. Reproducibility

Run

```text
python tools/check-full-residue-cartier-pareto.py
```

It constructs all one- and two-variable residue matrices exactly, computes
Smith forms of coordinate subsets and structured Pascal combinations,
checks the `p`, `p^3`, rank, and full-packet assertions, and records the
Fourier determinant ledger.
