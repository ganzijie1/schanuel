# T4 Wronskian determinant-line to Common--Roy scalar descent no-go

Date: 2026-11-27

## 0. Verdict

At the synchronized depth

```text
B_N=floor(N^(3/5)),       h=B_N,       r=h+1,          (0.1)
```

the same-polynomial Roy--Wronskian has enough analytic smallness and a
subcritical factorial price.  Nevertheless none of the three proposed
formal operations

```text
ordinary resultant / finite norm / primitive exterior saturation
```

can turn its orientation into the **same** Common--Roy integer generator
`a_N` without additional endpoint data.

The obstruction is exact homogeneity.  Under `P_N |-> c P_N`, `c>0`,

```text
a_N(cP_N)=c a_N(P_N),                                  (0.2)
omega_Wr(cP_N)=c^r omega_Wr(P_N).                      (0.3)
```

Here `omega_Wr` is the rank-`r` Wronskian determinant line.  A finite norm
of degree `d` or a homogeneous resultant changes the second weight from
`r` to a positive multiple of `r`.  Primitive exterior saturation instead
removes the common factor `c^r` and has weight zero.  For `r>1`, neither
weight can equal the weight-one law (0.2).

There is also a categorical obstruction.  If the old certificate is the
rank-one quotient `Q_N`, then

```text
Lambda^r(Q_N)=0,             r>1.                     (0.4)
```

Thus applying the old scalar map to the `r` Wronskian columns annihilates
their orientation.  Mapping instead to `Q_N^(tensor r)` does not help:
antisymmetrization is zero on a line in characteristic zero.  A nonzero map
from the determinant line must be a new oriented consumer, not an exterior
power of the old scalar consumer.

Consequently:

```text
SYNCHRONIZED_WRONSKIAN_SMALLNESS:              PROVED
SYNCHRONIZED_FACTORIAL_EXPONENT:               6/5 < 27/20
RAW_WRONSKIAN_ORIENTATION_WEIGHT:               r=h+1
COMMONROY_INTEGER_WEIGHT:                      1
PRIMITIVE_EXTERIOR_WEIGHT:                     0
FINITE_NORM_OR_RESULTANT_WEIGHT:               positive multiple of r
ADJACENT_WRONSKIAN_QUOTIENT:                   (r-1)! q(z_0)
DIVIDED ADJACENT QUOTIENT:                     q(z_0)
OLD_SCALAR_CONSUMER_TOP_EXTERIOR:               ZERO
DESCENT FROM WRONSKIAN DATA ALONE TO a_N:       IMPOSSIBLE
NEW BASED DETERMINANT-LINE CONSUMER:            OPEN
SCHANUEL_PROVED:                                FALSE
```

This no-go does not rule out a new based comparison that uses the full
augmented endpoint matrix and its primitive constant row.  It proves that
such a comparison is genuinely new information and cannot be manufactured
from the Wronskian line alone by norm, resultant or saturation.

## 1. The two incompatible scaling laws

Let

```text
Phi_P:F -> R
```

be the integral orbit--jet endpoint, linear in the selected polynomial
`P`, and let `C=Z*1` be the primitive constant line.  Assume the induced
rank-one certificate quotient has image

```text
im(Q_P -> C)=a(P) Z.                                  (1.1)
```

Replacing `P` by `cP` replaces `Phi_P` by `c Phi_P`.  Equivalently, in an
adapted matrix `A_P=[B_P;c_P]`, both `A_P` and `B_P` are multiplied by `c`.
The adjacent determinantal-divisor formula gives

```text
a(P)=Delta_s(A_P)/Delta_(s-1)(B_P),
a(cP)=c^s Delta_s(A_P)/(c^(s-1)Delta_(s-1)(B_P))
     =c a(P).                                         (1.2)
```

This proves (0.2); it is not a heuristic degree count.

Now choose one controlled jet `q=D^aP` and the multiplier flag

```text
q,Zq,...,Z^(r-1)q.
```

Every column is linear in `P`.  Therefore its top exterior vector has
weight `r`.  The exact Wronskian computation strengthens this to

```text
omega_Wr(P)(z_0)
 = F_r q(z_0)^r,
F_r=product_(j=0)^(r-1) j!,                           (1.3)
```

and proves (0.3).  Hence no natural equality

```text
omega_Wr(P) = unit * a(P)
```

can hold for all integral scalar base changes when `r>1`.

There is exactly one natural way to restore weight one: compare two
**adjacent** Wronskian flags.  Section 2.1 proves that this quotient is
`(r-1)!q(z_0)`, or `q(z_0)` after divided-row normalization.  It collapses
the `r`-fold smallness back to one Roy factor and still does not produce
`a_N`.

This remains true if the selected Roy polynomial is subsequently required
to be primitive.  Primitivity chooses one representative after the maps
have been built; it does not turn two functors with different scalar-base-
change laws into the same functor.  Any proposed based comparison must
commute with extension and rescaling before primitive normalization.

## 2. Primitive exterior saturation removes rather than returns the scalar

Write `q=c q_0`, where `q_0 in Z[Z,W]` is primitive in its coefficients.
For clarity, freeze the other variables and consider the multiplication
flag

```text
L(q,r)=q Z[Z]_(<r) subset Z[Z]_(<r+deg q).             (2.1)
```

The primitive flag `L(q_0,r)` is saturated.  Indeed, if

```text
m f=q_0 g,       f,g integral,       deg g<r,
```

then `q_0|f` in `Q[Z]`; Gauss's lemma makes the quotient integral, and its
degree is `<r`.  Thus `f in L(q_0,r)`.

It follows that

```text
Sat L(q,r)=L(q_0,r),
[L(q_0,r):L(q,r)]=c^r.                                (2.2)
```

Equivalently, the gcd of the maximal minors of the multiplication matrix
is `c^r`.  Primitive Pluecker normalization divides the top wedge by this
factor.  Therefore

```text
pl_prim(L(cq_0,r))=pl_prim(L(q_0,r))                  (2.3)
```

up to orientation: it has scaling weight zero.

This is useful for removing artificial coefficient content, but it cannot
recover the weight-one integer `a(P)`.  In the smallest model, the old
certificate is multiplication by `c`, so `a=c`; the rank-`r` flag is
`cI_r`, whose raw determinant is `c^r` and whose primitive exterior after
saturation is `1`.  The three quantities

```text
c,        c^r,        1                               (2.4)
```

are respectively the rank-one certificate, raw determinant and primitive
determinant line.  No choice of sign identifies them for arbitrary `c` and
`r>1`.

### 2.1 The adjacent determinant quotient is weight one but not `a_N`

Let `delta_r` denote the evaluated ordinary Wronskian of the first `r`
multiplier columns.  From (1.3),

```text
delta_r=F_r q(z_0)^r,
delta_(r-1)=F_(r-1) q(z_0)^(r-1).
```

Therefore

```text
delta_r/delta_(r-1)=(r-1)! q(z_0).                    (2.5)
```

For divided rows the ratio is exactly `q(z_0)`.  On the integral
coefficient side, the corresponding ratio of saturation indices is
`c^r/c^(r-1)=c=content(q)`.  These are the natural adjacent quantities in
the Wronskian flag with scalar weight one.

Equation (2.5) is useful, but it does not solve descent:

1. it retains one small factor, not the `r` factors of the full determinant;
2. `q(z_0)` is generally transcendental and `content(q)` is a coefficient
   invariant;
3. neither is the adjacent Smith generator `a_N` of the complete
   relation-descended endpoint;
4. changing relation/augmentation data can change `a_N` while leaving the
   Wronskian flag and (2.5) unchanged.

The last point is an information-theoretic no-go.  A fixed flag `I_r` can
be paired with rank-one certificate maps `[m]` having generator `a=m` for
arbitrary positive `m`.  Every Wronskian, resultant and primitive exterior
invariant of the fixed flag is unchanged.  Thus no invariant of the
Wronskian flag alone determines `a_N`; the full augmented endpoint is
mandatory.

In the toy flag `cI_r`, one can recover `c` by taking the positive `r`th
root of its saturation index `c^r`.  This is not a determinant-line map.
In general the ordinary Wronskian also contains `F_r`, its analytic value
is not algebraic, and `content(q)` need not equal `a_N`.  Even when the root
is available, it discards the multiplicity amplification.

## 3. Norms and resultants preserve the wrong multiplicity

Suppose first that the relation algebra is finite of degree `d` over a base
domain and a norm exists.  Multiplicativity applied to (1.3) gives

```text
Norm(omega_Wr)
 =F_r^d Norm(q)^r.                                    (3.1)
```

The same formula holds for a resultant.  For a polynomial relation `G` of
degree `d` in the eliminated variable,

```text
Res(G,F_r q^r)=F_r^d Res(G,q)^r.                      (3.2)
```

Thus norm/resultant descent retains the `r`th power.  Extracting an `r`th
root merely returns `Norm(q)` or `Res(G,q)`: it discards the determinant
amplification, has no canonical integral sign/unit at all places, and still
does not identify the result with `a_N`.

Taking the adjacent quotient before the norm gives the same boundary:

```text
Norm(delta_r)/Norm(delta_(r-1))
  =((r-1)!)^d Norm(q),                                 (3.3)
```

so it is a one-factor branch norm, not the Common--Roy integer.

For the actual Schanuel relation variety the situation is worse.  It is
generally positive-dimensional, so there is no finite norm to `Q`.  A curve
norm eliminates one branch variable but lands in `Z[U]`; at
`U=log 2` it remains over the transcendental field `Q(log 2)`.  Further
finite norms over `Q(U)` do not change this.  Algebraic specialization that
both reflects zero and retains Roy-scale smallness is exactly the missing
anchored adelic comparison, not a formal norm construction.

The finite-place mismatch is already visible in the actual prototype
generator `a=3`.  A divided Wronskian built from a scalar carrying one
factor of three has determinant carrying `3^r`.  Its 3-adic valuation is
`r`, whereas `v_3(a)=1`.  Raw ordinary derivatives add the known factorial
valuation `v_3(F_r)`; they do not change the weight mismatch and cannot be
silently divided at primes `<=r`.

## 4. Synchronization does not repair descent

Take (0.1) with the unchanged Roy tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20).
```

The exact Wronskian audit gives, whenever the required nonzero jet and halo
exist,

```text
log |omega_Wr|
 <=-r N^u+O(r^2 log N).                               (4.1)
```

The exponents are

```text
rho=3/5,
2rho=6/5<u=27/20,             margin 3/20,
u+rho=39/20.                                          (4.2)
```

Thus the factorial/ordinary-Hasse cost is safely subcritical, with a wider
margin than at the former maximal theta depth.  This proves that lack of
analytic determinant smallness is no longer the obstruction.

But `r=B_N+1` grows.  The homogeneity mismatch also grows: raw determinant
and every finite norm/resultant have degree at least `r` in `P`, while the
adjacent Common--Roy generator remains degree one.  Taking a root divides
both the smallness gain and all repeated costs by `r`, reducing the object
back to one scalar factor.  Synchronization therefore sharpens rather than
removes the descent distinction.

## 5. Why the old scalar endpoint cannot receive the orientation

Let `pi:V->Q_N` be any linear map from the rank-`r` Wronskian packet to the
old rank-one certificate quotient.  Functoriality gives

```text
Lambda^r(pi):Lambda^r(V)->Lambda^r(Q_N)=0,       r>1. (5.1)
```

Trying to multiply the `r` scalar outputs is symmetric, while a determinant
is alternating.  Explicitly, the antisymmetrization map

```text
Lambda^r(V) -> Q_N^(tensor r)
```

induced by one `pi` is zero: every permutation acts trivially on the tensor
power of a line but appears with its sign.  This proves that neither
`a_N` nor `a_N^r` is obtained from the Wronskian determinant by repeating
the existing scalar consumer.

A nonzero target requires either:

1. `r` independent target lines before exteriorization, followed by a new
   based orientation map; or
2. a direct determinant-line functional constructed from the full
   augmented endpoint matrix.

Both are new consumers.  Their finite index, metric, evaluation identity
and relation totalization must be proved on the same object.

## 6. Exact remaining interface

The minimal weight-correct positive replacement is an **adjacent** record

```text
AdjacentWronskianCommonRoyComparison(N,p,P_N)
```

containing:

1. one saturated flag `V_(r-1) subset V_r` carrying the first `r-1` and
   `r` multiplier columns with their completed Roy rows;
2. one based comparison of the relative line
   `det(V_r) tensor det(V_(r-1))^(-1)` with the actual adjacent Common--Roy
   line `det(L_A) tensor det(L_B)^(-1)` whose integral generator is `a_N`;
3. an exact evaluation identity comparing `(r-1)!q(z_0)` from (2.5) with
   that same primitive certificate, including every multiplier/cofactor
   in the comparison rather than declaring `q(z_0)=a_N`;
4. a same-basis finite-index and archimedean metric ledger, including the
   factorial/small-prime cost once;
5. compatibility with the depth-`h+1` nonreduced relation fibre required by
   the literal Hasse totalization audit.

This adjacent formulation is strictly smaller than inventing `r` new
arithmetic target lines and is the only construction exposed by the present
audit with the correct scalar homogeneity.  It also makes the limitation
transparent: the full `rN^u` determinant gain cancels to one `N^u` factor.
Items 2--3 cannot be inferred from a raw Wronskian, its primitive Pluecker
line, or a branch resultant.  Until this record is constructed, the
Wronskian remains an analytic supplier rather than the Common--Roy
arithmetic certificate.

## 7. Reproduction

Run

```text
python computations/check_t4_sixterm_wronskian_commonroy_descent_nogo.py
```

The checker verifies the incompatible scaling laws, primitive saturation
of sample multiplication flags, the exact resultant power law, the
rank-one exterior obstruction, the prototype 3-adic mismatch and the
synchronized exponent margins.
