# T1: target-dependent two-window zigzag

Date: 2026-11-25

## 1. Status

This note continues Sections 9--10 of
`T1-CONSTANT-FACTOR-STABLE-FRAME.md`.  It does not prove the full T1
right-inverse bound.  It proves that the first transfer between the two
normalized spectral windows has an invertible symbol between every pair of
successive additive-jet layers.  This is the first uniform multi-generator
statement that cancels the central component before taking any power, and it
works inside the fixed rectangle.

The remaining problem is a finite-horizon matrix Pade lemma controlling all
higher transfer coefficients simultaneously.

## 2. Two normalized generators

Use the notation and the proved factorization from
`TWO-WINDOW-JET-WEYL-FACTORIZATION.md`.  Put `c=B+1`, let `W` be the divided
jet-data space, and normalize the two square windows at `U=0`:

```text
F(U)=M_0(U)M_0(0)^(-1),
G(U)=M_1(U)M_1(0)^(-1).
```

Thus `F(0)=G(0)=I`.  Their difference

```text
Delta(U)=G(U)-F(U)                                  (1)
```

is a target-dependent combination of all Hermite packets in the two
windows.  In particular `Delta(0)=0`: the two extreme central components
have already cancelled before any iteration.  This is fundamentally
different from taking powers of the single scalar killer of Section 10.

Let `W_<=r` be the data arising from polynomials of `X`-degree at most `r`.
Equivalently, these are the divided jet vectors whose components of order
greater than `r` vanish.  The Euler operator `E=Y partial_Y` preserves
`X`-degree.  Consequently its data matrix `C` preserves this flag.  On every
successive quotient

```text
W_<=r / W_<=r-1 = Q[Y]_<c                            (2)
```

its induced operator is the same operator `C_0`: apply `E` to a polynomial
of degree below `c` and record its values at `eta_j=2^j`.

## 3. The color transfer is invertible (proved)

Let

```text
Gamma(Y)=product_(j=0)^B (Y-eta_j),
R=Q[Y]/(Gamma),
D= multiplication by Y^c on R.                       (3)
```

Since none of the `eta_j` is zero, `D` is invertible.  Define

```text
Q_c = D C_0 D^(-1) - C_0 + c I.                     (4)
```

**Proposition.** `Q_c` is invertible for every `c>=1` and every set of `c`
distinct nonzero nodes (not only the geometric nodes `2^j`).

**Proof.** Represent an input class by the unique polynomial `p` of degree
less than `c`.  Let `q`, also of degree less than `c`, be determined by

```text
Y^c q = p mod Gamma,
Y^c q-p = Gamma s,       deg s<c.                    (5)
```

At a root `eta` of `Gamma`, formula (4) gives

```text
(Q_c p)(eta)
 = eta^c(Eq)(eta) - (Ep)(eta) + c p(eta)
 = (E(Gamma s)-c Gamma s)(eta)
 = eta Gamma'(eta)s(eta).                            (6)
```

If `Q_c p=0`, the distinct nonzero roots and (6) imply that `s` vanishes at
all `c` roots.  Since `deg s<c`, one has `s=0`.  Equation (5) then says
`Y^c q=p` as polynomials.  But `deg p<c` and `deg q<c`, so `q=p=0`.
Thus the kernel is zero, and the endomorphism of the `c`-dimensional space
is invertible.  QED.

The same argument gives its determinant exactly.  In coefficient bases, the
map `q |-> s` obtained by dividing `Y^c q` by the monic polynomial `Gamma`
is triangular with diagonal one.  Multiplication by `Y^c` on `R` has
determinant `product_j eta_j^c`.  Passing between coefficients and node
values cancels the two Vandermonde determinants.  Formula (6) therefore
gives

```text
det Q_c
 = (product_j eta_j)^(1-c) product_j Gamma'(eta_j)
 = (-1)^(c(c-1)/2) (product_j eta_j)^(1-c)
   product_(i<j)(eta_j-eta_i)^2.                    (7)
```

This also identifies the one-time color conditioning: its determinant is a
Vandermonde-square quantity of logarithmic height `O(B^3)` in the raw
geometric coordinates (and is precisely the kind of factor removed by the
barycentric conjugation in T2).  It is not repeated once per additive layer.

This Euclidean-division proof is independent of numerical rank evidence.

## 4. Invertible adjacent-layer symbol (proved)

The exact two-window formula gives

```text
[U] Delta = L(D C D^(-1)-C+cI),                     (8)
```

where `L` raises divided jet order by one.  Because `C` preserves the flag
in Section 2, (7) raises it by at most one.  On each adjacent associated-
graded map it is precisely

```text
gr_r([U]Delta): Q[Y]_<c -> Q[Y]_<c,
                z |-> Q_c z,                        (9)
```

for `0<=r<A`.  Proposition 3 therefore proves that all these maps are
isomorphisms.  In particular,

```text
rank([U]Delta)=A(B+1),
ker([U]Delta) has dimension B+1.                   (10)
```

This is the desired nondegenerate zigzag at the level of principal symbols:
one transfer consumes one factor of `U` and moves exactly one additive
layer, with no loss in the color direction.  It also explains why the
diagonal twist `D` cannot be discarded: it is part of the invertible
Euclidean operator (4).

## 5. Why this does not yet prove T1

Composing the data endomorphism `Delta` keeps every intermediate state in
the fixed `n`-dimensional rectangle, so it avoids the ambient Rees degree
obstruction for the scalar powers `R^r`.  Moreover, each use of `Delta`
has the exact two-generator realization

```text
Delta z = F(-z)+Gz.                                 (11)
```

However, `Delta(U)/U` has degree as large as `A-1`.  Naively composing (10)
therefore makes the coefficient degree grow like `A` at each layer, rather
than by one.  The invertibility of its first symbol does not, by itself,
cancel the upper `U`-tails.

The remaining sufficient statement is the following structured lemma.

**Twisted finite-horizon Pade lemma (unproved).**  For the particular Weyl
pair `(F,G)` above, every constant target has a representation

```text
F(U)a(U)+G(U)b(U)=e,
deg a, deg b <= C A                                 (12)
```

with an absolute `C` independent of `B` (conjecturally `C=1/2`).

A proof must use the higher coefficients

```text
[U^s]Delta = L^s/s! (D(C+cI)^sD^(-1)-C^s)          (13)

together, as a matrix Pade or block-Hermite cancellation, so their upper
tails cancel rather than accumulate.  Equation (9) supplies the missing
regular pivot at every additive step, but a rigorous finite-horizon
elimination still has to show that pivoting never pays once per color.

Thus the multi-generator route has advanced from a proposed mechanism to a
uniform invertible principal-symbol theorem, but T1 remains open.

## 6. Exact audit

`computations/t1_twisted_transfer_principal_symbol.py` independently builds
`Q_c` using (5), compares it with every adjacent block of `[U]Delta`, and
checks (10) over a bounded exact grid.  The computation is a regression test;
Sections 2--4 are the general proof.
