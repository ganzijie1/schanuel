# Primorial HN core and the codimensional Roy consumer

Date: 2026-11-28

## 0. Verdict

Let

```text
J_h[i,j]=(h)_i j^(h-i),
L=ker(J_0,...,J_(T-1)) intersect Z^(m(B+1)),
ell_a(P)=(D^a E P)(0,1),
D=partial_Z+X partial_X,  E=X partial_X.
```

The first primorial quotient is only the first member of a hierarchy.  Put

```text
L_a=L intersect ker ell_0 intersect ... intersect ker ell_(a-1).
```

For every prime

```text
max(m-1,B)<p<T-a,
```

one has `row_(p+a)(J)=ell_a (mod p)`, and hence

```text
ell_a(L_a) subset p Z.                              (0.1)
```

In the stable range

```text
m>R,  T<=(m-R)(B+1)+R,                             (0.2)
```

the rows `ell_0,...,ell_(R-1)` are independent modulo the longitudinal
rows.  Thus every inclusion `L_(a+1) subset L_a` has codimension one.  At
the active schedule one may take, for example,

```text
R=floor(m/log N)=N^(6/5+o(1)).                     (0.3)
```

For every `a<R`, the primitive image of `ell_a|L_a` contains a primorial of
logarithm `(1+o(1))T`, whereas the ambient coefficient norm of `ell_a` has
logarithm `O(a log(a+B))=o(T)`.  Therefore the raw lattice contains an
`R`-step bad HN flag.  Removing only `ell_0` does not repair the obstruction.

The second conclusion is equally important.  The actual Roy endpoint does
not consume all of `L/16L`.  It consumes one polynomial in the filtered good
marked set.  Full transverse span entered earlier as a sufficient way to
cover every residue class.  Consequently a codimension-`R` replacement is
logically possible, but only after proving the new same-object incidence

```text
G_N^mark intersect (L_R/16L_R) != empty             (0.4)
```

and a Roy-small representative of such a class.  No current theorem proves
(0.4) at the active growing box.  The earliest indispensable line is the
mod-16 target-span/incidence line, not an endpoint determinant or the zero
estimate.

```text
PRIMORIAL_HIERARCHY:                                PROVED
STABLE_INDEPENDENT_TRANSVERSE_RANK:                 R
ACTIVE_PROVED_BAD_HN_FLAG_RANK:                     N^(6/5+o(1))
DELETE_ONLY_ELL0_SUFFICIENT:                        FALSE
FULL_TRANSVERSE_SPAN_REQUIRED_BY_ROY_ZERO_ESTIMATE: FALSE
FULL_SPAN_USED_BY_ALL_COSET_COVERING_SUPPLIER:      TRUE
CODIMENSIONAL_MARKED_CONSUMER:                      CONDITIONAL
FIRST_NEW_GATE:                                     MARKED_INCIDENCE_INSIDE_L_R
SCHANUEL_PROVED:                                    FALSE
```

## 1. The hierarchy of prime-row congruences

On the coefficient box, `deg_Z<m` and `deg_X<=B`.  If
`p>max(m-1,B)`, then in characteristic `p`

```text
partial_Z^p=0,  E^p=E,  [partial_Z,E]=0,
D^p=E.
```

Therefore

```text
D^(p+a)=D^a E,
row_(p+a)(J)=ell_a mod p.                           (1.1)
```

If `c in L_a`, then `J_(p+a)c=0` whenever `p+a<T`; (1.1) proves
(0.1).  Writing `ell_a(L_a)=g_a Z`,

```text
product_(max(m-1,B)<p<T-a) p divides g_a.           (1.2)
```

This is sequential: divisibility of the `a`-th image is asserted after the
earlier transverse rows have been killed.  It is therefore a flag statement,
not `R` unrelated copies of the rank-one observation.

## 2. Independent rank and the effective short core

For a row relation package the longitudinal coefficients in `A`, with
`deg A<T`, and the transverse coefficients in `Q`, with `deg Q<R`.
Testing on `Z^iX^b` gives

```text
A^(i)(b)=-b Q^(i)(b),  0<=i<m, 0<=b<=B.             (2.1)
```

Equivalently, `A(t)+bQ(t)` is divisible by `(t-b)^m`.  Differentiating
`R` times and using `deg Q<R` shows that `A^(R)` is divisible by

```text
S(t)^(m-R),  S(t)=product_(b=0)^B(t-b).
```

Unless `A^(R)=0`, this forces

```text
deg A >= (m-R)(B+1)+R,
```

contradicting (0.2).  In the remaining case (2.1), first at `b=0` and then
at `b=1`, forces `A=Q=0`.  Hence

```text
rank[J_T;ell_0;...;ell_(R-1)]=T+R.                 (2.2)
```

The coefficient vector of `ell_a` is

```text
ell_a[i,j]=(a)_i j^(a-i+1)  (i<=a),                (2.3)
```

so

```text
log ||ell_a|| <= O(a log(a+B)+log(mB)).             (2.4)
```

For `R=m/log N`, (2.4) is `O(m)=o(T)`, while the logarithm of (1.2) is
`(1+o(1))T`, uniformly for `a<R`.  Each successive quotient therefore has
a primitive dual scale `exp(-Omega(T))`.  In determinant language, if
`Q_R=L/L_R`, the raw transverse row lattice has index at least
`product_(a<R) g_a` in the primitive dual quotient lattice.  Consequently
its normalized dual determinant has logarithm at most

```text
-Omega(RT)+O(sum_(a<R) a log(a+B))=-Omega(RT).       (2.5)
```

This proves a bad HN core of rank `R`; it does not claim that arbitrary
ambient representatives of all `R` primitive dual generators are
simultaneously orthogonal or short.

The rigorous stable-range argument supplies `R=N^(6/5+o(1))`, not
`Theta(T)`.  Congruences exist through `a<T`, but beyond the stable rank the
augmented rows can become dependent, and for `a` comparable with `T` the
raw row norm in (2.4) is no longer negligible.  Thus `Theta(T)` must not be
credited as a short independent HN rank.

## 3. Parameter effect of deleting the core

At the active schedule

```text
m=N^(6/5+o(1)), B=N^(3/5+o(1)), T=N^(27/20+o(1)),
d=m(B+1)-T=N^(9/5+o(1)).
```

For (0.3),

```text
R/d=N^(-3/5+o(1)),
RT=N^(51/20+o(1)) < N^(27/10+o(1))=log covol(L),
T+R=(1+o(1))T.                                     (3.1)
```

Thus `L_R` has rank `d-R=d(1-o(1))`.  The primorial determinant correction
has power `51/20`, below the existing total covolume power `27/10`; divided
by rank, its change has power `3/4`, below the current average-slope power
`9/10`.  The active coefficient entropy and the endpoint analytic exponent
are unchanged.

The rank-one theta/local-CLT supplier would nevertheless have to be rerun
for the augmented observation matrix `[J_T;ell_<R]`.  Its row count has the
same leading exponent, but nonconsecutive normal rows and their finite
indices are new same-object data; the old theta theorem cannot simply be
quoted unchanged.

## 4. Where full span enters the consumer chain

The audited chain is

```text
rank-one theta on L^dual
 -> all primitive exterior bounds
 -> last-minimum / all-coset covering on L
 -> hit a good class in G_N^mark subset L/16L
 -> choose one Roy-small marked polynomial P_N
 -> endpoint determinant and Roy zero estimate for P_N.              (4.1)
```

The first two arrows are metric suppliers.  The third is where the current
proof asks to control every direction of `L`: Jarnik covering or a full
mod-16 packet is used to guarantee an arbitrary prescribed class.  The
literal target-specific compiler, however, asks only

```text
image(Phi_N) intersects G_N^mark.                   (4.2)
```

It does not ask `image(Phi_N)=L/16L`.

After replacing `L` by `L_R`, (4.1) remains valid with `L_R` everywhere up
to the incidence arrow, provided one proves (0.4).  The selected polynomial
still has the original `T` longitudinal zeros, the same coefficient box,
and the same halo inequalities.  The extra equations `ell_<R(P_N)=0` only
strengthen local normal vanishing.  The endpoint determinant/zero-estimate
stage consumes the resulting polynomial and its marked edge; it has no
separate demand that the discarded quotient `L/L_R` be represented.

## 5. The earliest unresolved marker

The exact first missing statement is the codimensional analogue of the H12
target-span clause:

```text
CodimensionalMarkedIncidence(N,R):
  choose g_(N,R) in G_N^mark intersect L_R/16L_R;
  find literal same-owner x_1,...,x_s in (8s)^(-1)K_N intersect L_R;
  prove g_(N,R) in span_(Z/16){x_i};
  retain the labelled relative edge under the centered combination.
                                                                  (5.1)
```

If (5.1) holds, the existing centered-combination compiler outputs one
`P_N in K_N intersect L_R`, and all downstream endpoint statements apply to
that same object.  If (5.1) fails, the failure occurs before the endpoint:
some character of `L_R/16L_R` separates the Roy-small packet from every good
marked class.

Existing fixed templates do not settle (5.1).  Multiplication by `Z^R`
does force `ell_0,...,ell_(R-1)` to vanish and preserves longitudinal order,
but fitting it in the box requires starting with `deg_Z<m-R`; moreover the
labelled mark and Roy metric must be transported on that exact growing
family.  The known fixed-width marked seed does not fit the active depth.

Therefore the structurally correct next target is a **bulk HN truncation
with marked incidence**, not full semistability and not another integral
owner optimization.

## 6. Reproduction

Run

```powershell
python computations/check_t4_primorial_hn_core_codimensional_consumer.py
```

The checker verifies (1.1) in finite characteristic, exact stable augmented
ranks, sequential image divisibility in small saturated kernels, and all
active exponent comparisons and report markers.

