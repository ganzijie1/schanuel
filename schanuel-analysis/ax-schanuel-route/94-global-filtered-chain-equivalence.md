# Global filtered chain equivalence before source saturation

## 1. The three exact changes of coordinates

The centered coefficient complex is subjected to three invertible changes
on every finite radial truncation.

1. The binomial spectral transform replaces the centered powers by the
   finite exponential packets indexed by `0<=u,v<B` (notes 76 and 85).
2. The Weyl--Appell transform replaces each square-free frequency block by
   an ordinary polynomial Jordan chain (notes 62 and 75).
3. On the lower and upper cone charts, the gauges `Phi_-` and `Phi_+` of
   note 88 replace the corresponding centered exponential coordinate by a
   monomial cone coordinate.

All three maps are finite unitriangular matrices after truncation.  They
preserve row rank and filtered homology over characteristic zero.

## 2. Exact transition on every factor

On the Veronese cover the lower-to-upper transition is

```text
G=exp(D),       D=v(x)partial_x-v(y)partial_y,   (2.1)
```

with `v` given by the Koszul iterative logarithm in note 89.

### THEOREM 2.1 -- FULL TRANSITION CHAIN MAP

The transition (2.1) extends to a filtered chain automorphism of the tensor
product of:

```text
the parity-split rectangle Koszul resolution,
the odd Veronese matrix factorization,
the finite Weyl--Appell frequency module.         (2.2)
```

Its associated graded is the identity on the cone symbol, followed by the
successive homogeneous transition derivations of note 89.

### Proof

Theorem 2.1 of note 90 gives the explicit lift to the rectangle Koszul
resolution.  It preserves parity and therefore the even ring `R`, the odd
module `M`, and the matrix factorization resolving `M`.

On a frequency summand, applying `D` to

```text
polynomial(x,y) exp(lambda y^2)                  (2.3)
```

again gives an exponential with the same frequency times a polynomial.
Thus `D` preserves every finite polynomial thickening of the frequency
module.  The canonical Weyl pair `(Q,X)` of note 75 conjugates this action
to ordinary differentiation and multiplication; Corollary 3.1 there proves
that all normal-ordering corrections close inside the same finite complex.

The transition need not commute with one fixed chart differential.  The
correct identity is the chain-conjugacy relation

```text
G d_- = d_+ G,                                   (2.4)
```

because `d_-` and `d_+` are obtained from the same analytic coefficient
map by the two gauges.  The rectangle lift above and Weyl closure make both
sides of (2.4) well-defined on (2.2).  Exponentiation is finite on a fixed
radial truncation, and its action is exactly substitution by `G`, proving
the chain-automorphism claim between the two chart models.

## 3. Cech descent and the vertex

The two gauges identify the actual lower and upper chart complexes with the
same monomial Weyl--Veronese model.  Theorem 2.1 identifies their overlap
by its actual transition, not only by its leading symbol.

The Cech sequence on the punctured cone is exact through degree one by note
74.  At the vertex, the lifted transition acts on the full rectangle
Koszul resolution, which is exact by note 64.  Therefore descent introduces
no unidentified homology.  In particular, the former targets

```text
WEYL-VERONESE-CHAIN-LIFT,
APPELL-PULLBACK-TRIANGULARITY,
KOSZUL-VERONESE-TRANSITION                       (3.1)
```

are closed over characteristic zero at the level of rank and exactness.
The integral clauses of `APPELL-PULLBACK-TRIANGULARITY`, including the
denominator and content bounds, remain separate.

## 4. Complete unsaturated boundary law

Let

```text
r(q)=floor(q/B),
delta(q)=3r(q)+(r(q) mod 2),
g_L(q)=B+2q-delta(q).                            (4.1)
```

### THEOREM 4.1 -- ALL-BLOCK CENTRAL-INTERVAL STRICTNESS

At every radial order before source saturation, the coefficient image is
exactly

```text
span {ell_(q,n):
      -L-q+c_r<=n<=L+q-c_r},                     (4.2)
c_r=floor((3r+1)/2),       r=r(q).               (4.3)
```

Hence its dimension is `g_L(q)`, and

```text
rank J_L(T)=G_L(T):=sum_(q<T)g_L(q)              (4.4)
```

whenever `G_L(T)` has not reached the source dimension.

### Proof

By Sections 1--3, the actual filtered complex is chain-equivalent to the
parity Koszul--Veronese boundary complex.  Its local chart homology supplies
the baseline generator series, and the odd module's two-periodic matrix
factorization supplies the odd-tail series.  From notes 63 and 73 the total
minimal-generator series is

```text
4t+2t^2/(1-t)+2t^3/(1-t^2)
 =(4t+2t^2)/(1-t^2).                             (4.5)
```

The active relation dimensions obtained by summing (4.5) are

```text
delta_r=3r+(r mod 2),                            (4.6)
```

so the order-`q` image has dimension (4.1).  Note 84 constructs every row
in the central interval (4.2); its length is exactly `g_L(q)`.  Equality of
dimensions proves strictness and (4.4).

The actual extreme representatives are the baseline chart identities of
note 56 and the CRT tail lifts of note 69.  Even tails are boundaries and
odd tails represent the nontrivial `M` class by note 63, agreeing with
(4.5).

## 5. Remaining finite-source problem

Theorem 4.1 determines the row rank only while `G_L(T)` is below the source
dimension

```text
M^2,       M=(L+1)(2L+1).                        (5.1)
```

To conclude

```text
rank J_L(T)=min(M^2,G_L(T))                      (5.2)
```

for every `T`, one must still prove that the kernel bundle of note 83 has
natural cohomology at the crossing.  This is no longer a boundary-chain
exactness question.  It is the finite-source saturation and balancedness
problem, followed by lowest-weight base-point freeness from note 80.

The arithmetic lattice problem also remains: the Appell and CRT
normalizations contain factorial denominators.  It affects the later
product-formula height estimate, not the characteristic-zero rank theorem
proved here.
