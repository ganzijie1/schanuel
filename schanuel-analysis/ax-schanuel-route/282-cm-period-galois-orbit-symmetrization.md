# CM period relations by Galois-orbit symmetrization

## Status

- `THEOREM` records the main result of Shawn Krisman, *De Rham--Betti
  groups of abelian varieties with abelian complex multiplication*,
  Hexagon preprint `2611.01273v1` (28 November 2026).
- `AUDIT` checks the logical mechanism of the twelve-page proof.
- `TRANSFER` isolates what can and cannot be imported into the present
  Schanuel project.

This identifier is **not** `arXiv:2611.01273`.  The arXiv paper with that
number is Yuxin Lin's unrelated paper on Artinian reduction and the largest
intersection problem.  The period paper is hosted by Hexagon under an
arXiv-like identifier.

## 1. Exact result

Let `B/Qbar` be isogenous to a product of simple abelian varieties with CM
by fields abelian over `Q`.  The paper proves

```text
G_dRB(B) = MT(B).
```

More generally it suffices that `End^0(B)` contain a commutative subalgebra
of dimension `2 dim B` which is a product of abelian number fields.  Thus
every rational de Rham--Betti class on every power of `B` is a Hodge class
and therefore a motivated class.  The result applies to Jacobians of all
Fermat curves and to the indicated cyclic quotients

```text
y^N = x^a (1-x)^b.
```

This is a substantial new family for the **rational-coefficient motivated
de Rham--Betti conjecture**.  It is not the full Grothendieck period
conjecture and not even the corresponding `Qbar`-coefficient statement.
The latter remains open already for a product of two non-isogenous CM
elliptic curves.

## 2. The proof mechanism

### 2.1 Enlarge to all CM types

Let `E/Q` be an abelian CM field containing the CM fields in the original
problem, let `G=Gal(E/Q)`, and let `c` be complex conjugation.  For every CM
type `Psi` of `E`, choose an abelian variety `A_Psi` and form

```text
A_E = product_Psi A_Psi.
```

The original `H^1(B)` is a direct summand of copies of `H^1(A_E)`.  Hence it
is enough to prove the group equality for `A_E`.  Taking **all** CM types is
the decisive symmetrization; it turns every indicator of a CM type into an
actual weight.

### 2.2 Compute the Mumford--Tate character module

The CM action puts `MT(A_E)` inside a split torus after base change.  Pairing
characters with all Galois conjugates of the Hodge cocharacter embeds its
character group in functions on `G`.  Rationally the image is

```text
X^*(MT(A_E))_Q = Q * 1_G  +  Q[G]^-,
```

where `Q[G]^-` is the part on which `c` acts by `-1`.  Since `G` is abelian,
`Q[G]` is a product of cyclotomic fields, so this representation is
semisimple and multiplicity-free.

Let `Lambda` be the characters of `MT(A_E)` which vanish on `G_dRB(A_E)`.
It is saturated and Galois-stable.  The determinant surjectivity of
`G_dRB -> G_m` (ultimately using the transcendence of `pi`) excludes the
constant summand.  If `Lambda` were nonzero, multiplicity-freeness would
force it to contain an entire odd simple summand `C_O`.

### 2.3 Produce a two-weight witness

The elementary new lemma says that every odd simple summand `C_O` contains
a nonzero vector with coefficients in `{0,+1,-1}`.  If a character in the
orbit has cyclic image of order `n`, one uses

```text
(1-c) product_(odd primes q dividing n) (1-h_q).
```

Its Fourier transform is supported exactly on the faithful characters of
that cyclic quotient, hence exactly on one rational character orbit.  Its
terms are distinct, so its coefficients are `0,+1,-1`.  Anti-invariance
under `c` then writes it as

```text
1_S - 1_S'
```

for two distinct CM types `S,S'`.

Thus any hypothetical extra relation contains a difference of two actual
`H^1` weights.  The associated character acts on the one-dimensional space

```text
Hom(V_(S'^-1,1), V_(S^-1,1)).
```

It is trivial on `G_dRB`, so full faithfulness gives an actual abelian-variety
endomorphism.  Every such endomorphism is a Hodge class and is therefore
fixed by `MT`; but the selected weight difference is nonzero on `MT`.  This
contradiction gives `Lambda=0`.

## 3. Audit of the genuinely transcendental input

The paper does not prove a new lower bound for periods.  Its transcendence
inputs are existing theorems:

1. Full faithfulness on `H^1`, derived from Wuestholz's analytic subgroup
   theorem (or older Schneider--Lang methods in the rational setting).
2. Surjectivity of the determinant, using the transcendence of `pi`.

The new work is representation-theoretic: enlargement to all CM types,
multiplicity-freeness, and the `{0,+/-1}` Fourier witness.  The proof chain
is internally coherent: saturation justifies passing from `Lambda_Q` back
to `Lambda`, and invariants commute with scalar extension because the group
is reductive in characteristic zero.

### 3.1 Version-one audit warning

This is a twelve-page `v1` preprint, dated 28 November 2026, and it declares
substantial assistance from Anthropic Claude models.  It is not a refereed
paper.  The formal proof of Theorem 4.1 is coherent on the checks above, but
most transcendence and Tannakian inputs are imported from the cited
literature rather than reproved.

Remark 6.3 contains a harmless but visible typo: the displayed quotient is
printed as `p(S^{-1},1)/p(S^{-1},1)`, which is identically one.  From Step 3
and Lemma C it must read

```text
p(S^{-1},1)/p(S'^{-1},1),  S != S'.
```

This typo occurs only in the retrospective remark, not in the proof of
Theorem 4.1 or Proposition 5.2.

## 4. Why the coefficient restriction matters

For one monomial `P_n` in CM periods, the paper does **not** prove

```text
P_n in Qbar^* (2 pi i)^k  =>  P_n is a Hodge relation.
```

It proves this only when the same assertion holds for every monomial in the
full Galois orbit `P_(s n)`, with the same `k`.  The orbit can then be traced
to a rational de Rham--Betti class.  With `Qbar` coefficients the relation
lattice need not be Galois-stable, so the multiplicity-free argument has no
reason to capture a two-weight difference.

This is not a cosmetic limitation: the paper explicitly notes that the
`Qbar` case is open for two non-isogenous CM elliptic curves.

## 5. Transfer to the Schanuel project

### 5.1 Useful principle

The reusable pattern is

```text
close a relation under a finite symmetry group
    -> decompose a multiplicity-free rational relation module
    -> find a bounded-support witness in every simple component
    -> reduce a high-degree relation to a degree-(1,1) obstruction.
```

This suggests a precise arithmetic target for our toric-cylinder branch.
Instead of estimating an arbitrary terminal Pluecker line directly, first
take the rational/Galois closure of its character packet and ask whether
every simple constituent contains a bounded-support two-frequency witness.
If so, the large confluent determinant could be replaced by a low-support
obstruction before applying the product formula.

### 5.2 Present obstruction

The general Schanuel counterexample has neither an abelian CM Galois group
nor a multiplicity-free character module.  More seriously, an individual
algebraic relation at a transcendental point is analogous to the open
`Qbar`-coefficient case: it need not carry its entire Galois orbit with it.
Taking a norm over a field of definition restores rationality but introduces
degree and height costs, exactly the dilution already isolated in Notes 267,
268, and 276.

Therefore this paper does not currently close the factorial/normalization
barrier of Notes 269 and 271.  It does, however, identify a more economical
way a closure could occur: prove orbit stability first and then search for a
bounded-support witness, rather than control the maximum slope of the whole
jet determinant.

### 5.3 The proposed concrete test

For the two-frequency subpacket of Note 266, let the finite symmetry group
generated by coefficient-field conjugation and inversion act on the
frequency-difference module.  Determine:

1. whether its rational semisimplification is multiplicity-free;
2. whether every constituent meeting the terminal relation lattice contains
   a vector supported on `O(1)` frequency differences;
3. whether orbit symmetrization costs only `O(deg K)` rather than the
   `n T^2 log n` factorial scale.

A positive answer would provide the analogue of the CM paper's Step 3.  A
negative answer would explain structurally, rather than only metrically, why
the current toric packet cannot inherit the period argument.

This test is carried out in Note 283.  Its answer is negative: inversion
has two isotypic pieces with multiplicity `Theta((U+1)n^2)`, Galois closure
only tensors these multiplicity spaces with a regular representation, and
the Galois norm multiplies rather than removes the aligned factorial
content.  Thus the CM compression cannot be transferred from the available
finite symmetries alone.

## 6. Consequences for the numerical targets

- `pi+e`: the paper gives no relation involving `e`; the exponential value
  `e=exp(1)` is not in the pure CM-period category used here.
- `log(2) log(3)`: logarithms belong naturally to mixed/Tate or 1-motive
  settings, not to `H^1` of pure CM abelian varieties.  The theorem neither
  proves its irrationality nor supplies a direct lower bound.
- Schanuel: the result is evidence that rational orbit closure can turn a
  large period-relation problem into a low-degree one, but its missing
  `Qbar` statement mirrors the exact arithmetic difficulty in a numerical
  Schanuel counterexample.

Note 288 makes this mirror exact using the toric 1-motive
`[Z -> G_m^m]`: the additive cylinder is a `Qbar`-rational logarithm line,
and algebraic-coefficient de Rham--Betti fullness would exclude it.  The CM
paper's rational-coefficient theorem stops precisely one coefficient level
short of that target.

## Sources

- Shawn Krisman, *De Rham--Betti groups of abelian varieties with abelian
  complex multiplication*, Hexagon `2611.01273v1` (2026), especially
  Theorem A, Lemma C, Theorem 4.1, Proposition 5.2, and Remarks 6.1--6.3.
- T. Kreutz, M. Shen, C. Vial, *de Rham--Betti classes with coefficients*,
  arXiv:2206.08618v3, for the group-theoretic/full-faithfulness inputs and
  the rational-versus-algebraic coefficient distinction.
- J.-B. Bost, F. Charles, *Some remarks concerning the Grothendieck period
  conjecture*, arXiv:1307.1045.
