# AFREC split-kernel common-bulk theorem

Date: 2026-11-26

## 1. Verdict

There is a nontrivial all-rank family in which the augmented map and its
boundary map admit **literally the same** Pascal/falling-factorial pivots,
specialization syzygies, and source basis change.  Both the finite
determinantal content and the Archimedean determinant volume then cancel
exactly; the only uncancelled factor is the returned boundary index.

The mechanism is not automatic for an arbitrary adjacent pair `[c;B],B`.
It is equivalent to an integral split-kernel condition: after choosing a
primitive returned vector in `ker B`, the restriction of `c` to a
unimodular complement must factor through `B` over `Z`.  Over `Q` such a
factorization is much weaker and can hide an arbitrarily large denominator.
Thus the result supplies a precise next interface for the actual Roy maps,
not finite-cutoff FREA.

## 2. Split-kernel interface

Let `S=Z e_* direct_sum S_0`, let `R` be based free, and let

```text
B_0:S_0 -> R,             lambda:R -> Z,             a != 0.       (2.1)
```

Define the boundary and augmented maps on the same source by

```text
B(t,x)=B_0 x,
M(t,x)=(a t+lambda(B_0 x), B_0 x).                          (2.2)
```

The integral target shear

```text
U(c,y)=(c-lambda(y),y),             det U=1                 (2.3)
```

gives the exact based identity

```text
U M = diag(a,B_0).                                           (2.4)
```

Consequently every relation or multilevel lowering generator `g` for
`B_0` is the same source vector `(0,g)` for `M`, and

```text
M(0,g)=(lambda(B_0g),B_0g).                                 (2.5)
```

All fraction-free cancellations among the `B_0g` therefore cancel their
constant components automatically.  No new specialized linear syzygy is
created in the bulk.  The only new pivot is `e_*`, whose image is `(a,0)`.

Conversely, suppose an adjacent pair `M=[c;B]` has a primitive
`e_* in ker B`, a unimodular splitting `S=Z e_* direct sum S_0`, and
`a=c(e_*) !=0`.  It has the form (2.2) under a shear fixing `R` if and only
if

```text
c|_(S_0) belongs to Hom_Z(R,Z) composed with B|_(S_0).       (2.6)
```

This is the **integral split-kernel interface** (`SKI`).  The necessity is
read from the upper-right block of (2.4), and sufficiency is (2.3).  If only
`d c|_(S_0)=lambda B|_(S_0)` is available, the same statement holds after
localizing at `d`, but `log d` is a returned-boundary cost and cannot be
put into the common bulk.

## 3. Determinant-line cancellation

Let `r=rank B_0`.  For any `r` source vectors `x_1,...,x_r`, put
`y_i=B_0x_i`.  In the orthogonal direct sum `R_R e_* direct sum R_R`,

```text
(a e_*) wedge M(0,x_1) wedge ... wedge M(0,x_r)
 =a e_* wedge y_1 wedge ... wedge y_r.                       (3.1)
```

The `lambda(y_i)e_*` terms vanish in the wedge.  Hence

```text
vol_M(e_*,x_1,...,x_r)=|a| vol_B(x_1,...,x_r)                (3.2)
```

**exactly**, independently of the size of `lambda`.  This is stronger than
bounding the norm of the shear `U`: the common Archimedean bulk disappears
before any condition-number estimate.

At every finite place, (2.4) implies

```text
cont_(r+1)(M)=|a| cont_r(B_0),                               (3.3)
```

where `cont_r` is the gcd of the nonzero maximal minors.  Thus the finite
determinant-line quotient also equals the single returned factor `|a|`.
Smith invariant factors can interlace when `a` is arbitrary; if the Smith
diagonal of `B_0` is `d_0|...|d_(r-1)` and `d_(r-1)|a`, the Smith diagonal
of `M` is literally

```text
d_0,...,d_(r-1),a.                                          (3.4)
```

## 4. An all-rank Pascal/factorial-path family

Fix integers `q>=0`, `J>=q`, and `s>=0`.  Define

```text
P_(q,J,s)[k,j]=(s+j)_k=k! binom(s+j,k),
0<=k<=q, 0<=j<=J.                                           (4.1)
```

This is the transpose orientation of consecutive-node ordinary-jet
evaluation: its columns are a Pascal/Krylov orbit in the falling-factorial
basis.  Translation by `s` is unimodular in that basis.  The first `q+1`
columns have determinant

```text
product_(k=0)^q k!,                                         (4.2)
```

and the complete rectangular matrix has Smith diagonal

```text
0!,1!,2!,...,q!.                                            (4.3)
```

For every `0<=j<J-q`, the specialized linear factorial-path syzygy is

```text
h_j=sum_(i=0)^(q+1) (-1)^(q+1-i) binom(q+1,i)e_(j+i),
P_(q,J,s) h_j=0.                                             (4.4)
```

These are not formal Pluecker relations.  They are the literal
`(q+1)`-st finite differences of the specialized Pascal/Krylov columns.
Moreover, the `h_j` form an integral basis of the kernel.  Indeed their
last coefficients are one, so they eliminate the tail columns by a
unitriangular source change; a vector left on the first `q+1` columns is
zero because (4.2) is nonzero.

Take `B_0=P_(q,J,s)`, any integral row `lambda`, and any nonzero `a` in
(2.2).  Then:

```text
boundary bulk pivots:   e_0,...,e_q,
augmented bulk pivots:  e_*,e_0,...,e_q,
bulk syzygies:          h_0,...,h_(J-q-1) on both sides.     (4.5)
```

The source replacement

```text
(e_0,...,e_q,e_(q+1),...,e_J)
 -> (e_0,...,e_q,h_0,...,h_(J-q-1))                         (4.6)
```

is unitriangular.  Its potentially large binomial coefficients are paid
zero times in the adjacent determinant quotient because (4.6) is literally
the same change on both sides.  Equations (3.2)--(3.3) become

```text
finite content of B_0       = product k!,
finite content of M         = |a| product k!,
Archimedean pivot volume B  = product k!,
Archimedean pivot volume M  = |a| product k!.               (4.7)
```

If `q!|a`, (4.3)--(3.4) give literal Smith lists

```text
B_0: 0!,1!,...,q!,
M:   0!,1!,...,q!,a.                                        (4.8)
```

Thus this is an infinite family, with arbitrarily many specialized
syzygies and growing factorial Smith content, in which the entire growing
bulk cancels and only the returned boundary survives.

## 5. Why the interface is necessary

The elementary family

```text
B_n=[p,p^n],             c=[1,0],
M_n=[c;B_n]                                                    (5.1)
```

has primitive boundary-kernel generator

```text
e_*=(p^(n-1),-1),        c(e_*)=p^(n-1).                    (5.2)
```

Therefore any split-kernel form has returned factor divisible by
`p^(n-1)`; equivalently the gcd of the `2 x 2` minors of `M_n` divided by
the gcd of the `1 x 1` minors of `B_n` is `p^(n-1)`.  The adjacent rank
jump and a common source do not bound the return.  A field-level compound
or common-right-factor criterion can detect rational compatibility, but it
does not supply the primitive vector, integral factorization (2.6), or the
size of (5.2).

For the actual Roy endpoint the reduced next theorem is therefore:

```text
1. construct a primitive returned vector e_* in ker B;
2. construct a unimodular complement S_0 stable under the declared
   Pascal/factorial-path lowering generators;
3. prove c|S_0=lambda B|S_0 over Z[D^(-1)];
4. prove log|aD| plus the residual chart height is o(N^u).   (5.3)
```

Steps 1--3 would turn the finite lowering algorithm into a simultaneous
one with literal common bulk.  Step 4 remains a genuinely arithmetic
estimate and cannot be inferred from Smith existence alone.

## 6. Status

```text
SPLIT-KERNEL COMMON-BULK THEOREM                    PROVED
SPECIALIZED LINEAR SYZYGIES FOR P_(q,J,s)           PROVED ALL RANKS
COMMON PASCAL/FACTORIAL PIVOTS                       PROVED ALL RANKS
FINITE DETERMINANT-CONTENT CANCELLATION              EXACT
ARCHIMEDEAN DETERMINANT-VOLUME CANCELLATION          EXACT
RETURNED-BOUNDARY FACTOR                             |a|
ARBITRARY ADJACENT PAIR SATISFIES SKI                FALSE
ACTUAL ROY SKI WITH SUBCRITICAL |aD|                 OPEN
FINITE-CUTOFF FREA                                   OPEN
SCHANUEL                                             NOT CLAIMED
```

## 7. Checker

Run

```text
python computations/check_afrec_split_kernel_common_bulk.py
```

The checker uses exact integer arithmetic for a range of `q,J,s,a,lambda`.
It verifies (2.4), all finite-difference syzygies, their unitriangular kernel
basis, the factorial Smith lists, maximal-minor contents, pivot volumes, and
the growing returned-boundary example.  Its largest matrix is `7 x 11`.
