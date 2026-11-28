# T4 six-term literal Hasse totalization and lower-filtration no-go audit

Date: 2026-11-27

## 0. Verdict

The integral identification

```text
TSym^h(Z^2)^* = Z[U,V]_h -> Z[T]_(<=h)
```

and the single-node Hasse translation matrix `C_h(3)` are genuine.  They do
not, however, descend as a rank-`h+1` packet through the current reduced
relation totalization.  There is an exact universal counterexample inside
the class of arbitrary fixed relation primes:

```text
S=Z[x],       P=(x),       delta=d/dx,       z=0.
```

At Hasse cutoff `h`, the evaluated relation differential is

```text
R_h[r,b]=r             if r=b+1,
R_h[r,b]=0             otherwise,             0<=r,b<=h.       (0.1)
```

Over `Q`, it has rank `h`, one-dimensional kernel and one-dimensional
cokernel.  More decisively, a Hasse row `ell` is a functional on the
relation-descended endpoint exactly when

```text
ell R_h=0.
```

The solution space is the single line `Q e_0^*`.  Thus only the zeroth
Hasse row descends; no two independent rows do.  Conjugating or composing
with the unimodular translation `C_h(3)` changes the representative of this
line but not its dimension or primitivity.

Consequently the following proposed implication is false:

```text
full integral coefficient/Hasse vector before relation descent
  => full integral vector after arbitrary-relation totalization.
```

This strictly denies a universal reduced-fibre totalization theorem and a
formal lower-filtration attachment obtained solely from Hasse functoriality.
It does not deny an eta-specific attachment through a new depth-growing
nonreduced fibre.  Such a construction must retain `h+1` normal layers
before evaluation, for example through `S/(p^(h+1))`, a Rees object, or an
equivalent derived thickening.

```text
ABSTRACT_TSYM_HASSE_VECTOR:                         PROVED
SINGLE_NODE_TRANSLATION_UNIMODULAR:                 PROVED
UNIVERSAL_REDUCED_ARBITRARY_RELATION_DESCENT:       FALSE
SMOOTH_PRINCIPAL_DESCENDED_HASSE_RANK:              1
CURRENT_LITERAL_QT4_DESCENDED_FREE_RANK:            2
FULL_ETA_PACKET_IN_CURRENT_LITERAL_ENDPOINT:         IMPOSSIBLE FOR h>=2
FORMAL_LOWER_FILTRATION_ATTACHMENT_FROM_TOP_SYMBOL: FALSE
DEPTH_GROWING_NONREDUCED_ATTACHMENT:                 OPEN
SAME_COLUMNS_COMMONROY_SMALLNESS:                    OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact descended-row computation

For the two-term Koszul resolution of `S/(x)`, ordinary Hasse--Schmidt
prolongation gives

```text
J_h(x)[r,b]=binom(r,b) delta^(r-b)x.
```

After evaluation at zero, only `r-b=1` survives, proving (0.1).  If
`ell=(ell_0,...,ell_h)`, then

```text
(ell R_h)_b=(b+1)ell_(b+1),             0<=b<h.       (1.1)
```

In characteristic zero, (1.1) vanishes precisely when
`ell_1=...=ell_h=0`.  Hence

```text
Hom_Q(coker R_h,Q)=Q e_0^*.                           (1.2)
```

This is a statement about the quotient consumed by an evaluation that kills
relation boundaries, not merely a rank count on the raw target.  Adding
mixed representatives or null-homotopies cannot produce more descended
rows: all such representatives define classes in the same one-dimensional
dual of `coker R_h`.

The integral statement is also primitive.  Since the first nonzero entry of
`R_h` is one, `e_0^*` is a primitive generator of the integral left kernel.
There can be torsion in `coker R_h` from the entries `2,...,h`, but maps from
that torsion to `Z` vanish and do not supply additional integral Hasse rows.

## 2. Translation and the TSym packet do not repair descent

In coefficient coordinates, the production vector is

```text
C_h(3)[k,i]=binom(i,k)3^(i-k).                         (2.1)
```

It is upper unitriangular and has inverse `C_h(-3)`.  If endpoint
coordinates are changed by `C_h(3)`, the relation differential is changed
by an integral based equivalence.  Therefore its cokernel and descended-row
rank remain one.  The unique descended row becomes the translated scalar
evaluation row; the other `h` rows remain boundary-sensitive.

On the eta owner, `TSym^h(C_eta)` has full rank `h+1` and Smith factors

```text
(1,168,...,168^h).
```

Composing this full-rank packet with any reduced-relation consumer factors
through (1.2), hence has rank at most one on the relation factor.  Its second
exterior power is zero.  The Smith computation before descent remains true,
but it is not a certificate after descent.

## 3. The actual literal endpoint is also too small

The literal first-conormal/four-face endpoint has already been computed for
every production window `q`:

```text
H_0(Tot_q)=Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6.  (3.1)
```

Thus its rational free rank is exactly two, independently of `q`.  Any
boundary-killing vector consumer on this endpoint has rank at most two, and
its third exterior power vanishes.  Since the eta packet has rank `h+1`, the
current literal endpoint cannot carry it for `h>=2`.

This obstruction is separate from the smooth-principal test.  The latter
disproves a universal arbitrary-relation theorem; (3.1) rules out the
specific current literal `q_T4` endpoint even if its relation presentation
is treated specially.

## 4. Why top-symbol compatibility does not attach lower filtration

The top principal symbol only identifies associated graded coefficient
rows.  A filtered same-object attachment must additionally be a chain map
through the relation complex.  In the smooth-principal test this chain-map
condition is exactly `ell R_h=0`.  The positive Hasse coefficient rows fail
it by (1.1).

Equivalently, the positive endpoint component is the surviving augmented
extension class from the evaluation-compatible null-homotopy audit.  Hasse
functoriality proves that this class is a cocycle; it does not prove that the
class is zero.  Already at `h=1`, the row `(0,1)` is not in the image of a
relation homotopy, even over `Q`.  Therefore neither the top-symbol formula
nor the mixed production exchange identity supplies the missing filtered
lift.

This gives the exact logical boundary:

```text
coefficient lattice identification:       survives;
production Hasse exchange before quotient: survives;
all h+1 rows kill relation boundaries:     false in general;
augmented lower-filtration null-homotopy:  extra, not formal;
```

## 5. Minimum viable replacement

A positive replacement must change the relation fibre, not just increase
the Hasse cutoff after setting `p=0`.  It must emit, on one based object key,

1. a depth-`h+1` nonreduced or Rees fibre retaining independent normal
   layers before evaluation;
2. a total differential whose boundary quotient still has free rank at
   least `h+1`;
3. the literal eta/production coefficient rows as boundary-killing
   functionals on that quotient;
4. an augmentation whose scalar quotient retains the distinguished nonzero
   Common--Roy class;
5. a charged integral comparison and smallness estimate on the same rows
   and auxiliary columns.

Merely applying `J_h` to a fixed reduced resolution fails item 2: for a
smooth principal relation its `H_0` and `H_1` dimensions are both one for
every `h`.  Enlarging the production window also fails, because (3.1) has
fixed free rank two.

The principal local model gives an exact depth threshold.  Replace `x` by
`x^nu`.  Since

```text
delta^a(x^nu)|_(x=0)=nu!       if a=nu,
                         0       otherwise,
```

the prolonged relation matrix has only its `nu`-th subdiagonal nonzero:

```text
J_h(x^nu)|_0[r,b]=r!/b!        if r=b+nu.              (5.1)
```

Consequently

```text
rank_Q J_h(x^nu)|_0=max(h+1-nu,0),
dim_Q coker J_h(x^nu)|_0=min(nu,h+1),                  (5.2)
```

and the descended integral Hasse rows have primitive basis
`e_0^*,...,e_(min(nu,h+1)-1)^*`.  Thus a fixed thickening order `nu` still
caps the packet at rank `nu`.  In this local principal model, retaining all
`h+1` Hasse rows is equivalent to

```text
nu>=h+1.                                               (5.3)
```

Equation (5.3) is a necessary and sufficient local multiplicity condition,
not yet a global Common--Roy attachment theorem.  Global totalization can
introduce further boundaries, saturation costs and analytic constraints;
without adding a new normal-layer factor it cannot turn the `nu` independent
rows in (5.2) into `h+1` independent rows of that same Hasse factor.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_literal_hasse_totalization_lower_filtration_nogo.py
```

The checker verifies (0.1) through cutoff twelve, the exact rational kernel,
cokernel and descended-row dimensions, primitivity of the scalar row, the
general depth formula (5.2), unimodularity and inverse of `C_h(3)`,
invariance of the descended rank under translation, exterior-rank failure,
and the status anchors above.
