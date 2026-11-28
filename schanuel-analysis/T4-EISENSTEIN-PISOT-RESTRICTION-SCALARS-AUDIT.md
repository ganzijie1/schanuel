# T4 Eisenstein--Pisot restriction-of-scalars audit

Date: 2026-11-27

## 0. Verdict

Fix `d=B+1>=2`, a prime `p`, and an integer `C>=3`, and put

```text
M=p*C^(d-1),
s=(-1)^d,
f(X)=X^d-M X^(d-1)+s p.                           (0.1)
```

The proposed algebraic number is genuine and useful at two separate local
interfaces.  The polynomial is Eisenstein at `p`; its large real root
`lambda` is a Pisot number; its other `d-1` conjugates lie in an annulus of
radius asymptotic to `1/C`; and multiplication by `alpha^k` has an exact
balanced Smith spectrum over `Z_p`.

For the actual boundary packet one must take `H=A+1` independent copies,
not concatenate maps with a shared source or target.  With

```text
N=H*d,       r=N-T,       k_h=T-h,
D=diag_h mult(alpha^k_h) on K^H,                  (0.2)
```

the local Smith exponents are the multiset union of the `H` block spectra.
They therefore **do accumulate**.  This correction is built into the exact
rank-`r` formula below.

The accumulated divisor still does not by itself provide the proposed
automatic bridge to a Taylor-small restriction of scalars.  A Pluecker
coordinate supported on small embeddings may contract at the distinguished
archimedean labelling, but it is algebraic rather than rational.  Its Galois
orbit permutes every selected embedding through all `d` conjugates.  The
orbit product sees only `Norm(alpha)=p`: all `C`-dependent Taylor contraction
is repaid by conjugate coordinates containing the large root.  After the
actual common rank-`r` Smith factor is removed, this orbit product has
nonnegative `p`-valuation, never a strict negative surplus.

The natural order `Z[alpha]` also has a discriminant of logarithmic size
`d log M+O(d log d+d log p)`.  Passing to the maximal order can reduce that
archimedean covolume, but the index occurs at the other finite places and is
not a free adelic improvement.  More importantly, it does not remove the
large embedding.

```text
EISENSTEIN_IRREDUCIBLE:                         PROVED
PISOT_ROOT_DISTRIBUTION:                       PROVED
SMALL_ROOT_UNIFORM_1_OVER_C_ANNULUS:           PROVED
P_LOCAL_POWER_BASIS_MAXIMAL:                   PROVED
GLOBAL_POWER_BASIS_MAXIMAL:                    FALSE_IN_GENERAL
LOCAL_MULTIPLICATION_SMITH_SPECTRUM:           PROVED
RANK_R_MINIMAL_EXTERIOR_VALUATION:             PROVED
H_LAYER_BLOCK_SMITH_ACCUMULATION:              PROVED
ACTUAL_BLOCK_RANK_R_VALUATION:                 PROVED
SMALL_CONJUGATE_GALOIS_NORM_SURPLUS:           NONE
SMALL_CONJUGATE_ONLY_Q_OWNER:                  DOES_NOT_EXIST
DISCRIMINANT_OR_OTHER_FINITE_INDEX_COST:        UNAVOIDABLE
AUTOMATIC_RESTRICTION_SCALARS_BRIDGE:          NO_GO_AS_STATED
PISOT_LAYER_WITH_NEW_LARGE_PLACE_CANCELLER:    OPEN
SCHANUEL_PROVED:                               FALSE
```

The no-go is scoped to the advertised mechanism on the actual block object
`K^H`: its common Smith divisor plus Taylor estimates only at the small
conjugates.  A future construction could still use this Pisot layer if it
supplies an independent, same-object estimate controlling the complete
Galois orbit, including every large-place Pluecker coordinate.  No such
estimate is supplied here.

## 1. Irreducibility, norm, and root distribution

All non-leading coefficients of `f` are divisible by `p`, while its
constant coefficient `s p` is not divisible by `p^2`.  Eisenstein's
criterion therefore proves that `f` is irreducible over `Q`.  If `alpha` is
any root, then

```text
[Q(alpha):Q]=d,
Norm_Q(alpha)/Q(alpha)=(-1)^d f(0)=p.            (1.1)
```

On `|z|=1`,

```text
|M z^(d-1)|=M=p C^(d-1)>p+1
                          >=|z^d+s p|.           (1.2)
```

Rouche's theorem applied to `-M z^(d-1)` shows that `f` has exactly
`d-1` roots in the open unit disk and one outside it.  Since `f` is real,
the unique outside root is real.  Moreover

```text
f(M-1)<0<f(M+1),
```

so it is a positive root `lambda` satisfying

```text
M-1<lambda<M+1.                                  (1.3)
```

Thus `lambda` is a Pisot number.  Every small conjugate `a` satisfies

```text
|a|^(d-1)=p/|M-a|,
rho_- < |a| < rho_+ <1,                          (1.4)

rho_-=(p/(M+1))^(1/(d-1)),
rho_+=(p/(M-1))^(1/(d-1)).
```

In particular both radii are `C^(-1)(1+O(1/M))`.  The replacement
`2p -> p C^(d-1)` really does prevent the Taylor radius from drifting to
one.  This analytic improvement is genuine; the obstruction below is its
ownership after restriction of scalars.

## 2. The integer-basis issue

Let `A=Z[alpha]`.  The power basis is an integral basis of this order, and
the trinomial resultant gives

```text
Disc(f)=(-1)^(d(d-1)/2) (s p)^(d-2)
        *[s d^d p-(d-1)^(d-1) M^d].             (2.1)
```

Consequently

```text
log |Disc(A)|
 =d log M+(d-1)log(d-1)+(d-2)log p+O(1).         (2.2)
```

Here the `O(1)` is harmless uniformly in the active range: the second term
inside the bracket in (2.1) dominates the first for `p>=2`, `C>=3`, and
`d>=2`.  For fixed `C` and growing `d`, already `d log M` is of order
`d^2 log C`.

Globally, the assertion `O_K=Z[alpha]` is false in general.  For example,

```text
d=2, p=2, C=10,
f=X^2-20X+2,
Disc(f)=392=7^2*8,
K=Q(sqrt(2)), Disc(K)=8,
[O_K:Z[alpha]]=7.                                (2.3)
```

What is true, and sufficient for the local Smith calculation, is

```text
O_K tensor Z_p = Z_p[alpha].                     (2.4)
```

Indeed an Eisenstein root is a uniformizer of the totally ramified degree
`d` extension `Q_p(alpha)/Q_p`, and its powers form an integral `Z_p` basis.
Thus `p` never divides the global power-basis index.  Other primes dividing
(2.1) may divide it, as (2.3) demonstrates.

Replacing `A` by `O_K` changes `Disc(A)` to
`Disc(K)=Disc(A)/[O_K:A]^2`.  This does not create free room in an adelic
ledger: the smaller archimedean covolume is exactly the enlargement by the
same index at the finite primes dividing `[O_K:A]`.  It also leaves (2.4)
and the large real embedding unchanged.

## 3. Exact local Smith spectrum

In the power basis `1,alpha,...,alpha^(d-1)`, multiplication by `alpha` has
`d-1` unit shift entries and last column

```text
(-s p,0,...,0,M)^T.
```

Its determinant is `p`, and its Smith spectrum over `Z_p` is

```text
(1,...,1,p).                                     (3.1)
```

The defining equation can also be written

```text
alpha^d=p u,
u=C^(d-1) alpha^(d-1)-s in O_(K,p)^*.            (3.2)
```

Write `k=q d+s_0`, with `0<=s_0<d`.  Multiplication by the unit `u^q`
does not change Smith factors.  Moreover `O_K/alpha^(s_0)O_K` is killed by
`p` and has `F_p`-dimension `s_0`.  Therefore

```text
Smith_Zp(mult(alpha^k))
 = (p^q repeated d-s_0 times,
    p^(q+1) repeated s_0 times).                 (3.3)
```

This is independent of `C`.  Making the small conjugates arbitrarily
smaller by increasing `C` supplies no additional `p`-adic Fitting gain.

For `1<=r<=d`, the gcd of the rank-`r` minors, equivalently the minimum
valuation in the `r`th exterior power, is the sum of the `r` smallest
Smith exponents:

```text
mu_r(k)=r*q+max(0,r+s-d),                         (3.4)
```

where the `s` in the displayed machine-readable formula denotes `s_0`.
In particular

```text
mu_r(k) <= r*k/d,
mu_d(k)=k.                                       (3.5)
```

Thus the exact finite-place logarithmic gain available to a rank-`r`
minor is

```text
G_p(r,k)=mu_r(k) log p <=(r k/d)log p.            (3.6)
```

By comparison, the natural power-order embedding has one-copy covolume

```text
(1/2)log|Disc(A)|
 =(d/2)log M+O(d log d+d log p),                  (3.7)
```

which is of order `d^2 log C` for fixed `C` and growing `d`.  This
discriminant cost is a one-time cost and could in principle be amortized
when `k` is much larger than `d^2`; it is therefore **not** by itself the
decisive no-go.  The decisive cost below is the large conjugate, which
recurs linearly in `k`.

### 3.1 The actual block-diagonal packet

Put `H=A+1`, `N=H d`, `r=N-T`, and `k_h=T-h` for `0<=h<H`.  The actual map
is the direct sum

```text
D=direct_sum_(h=0)^(H-1) mult(alpha^k_h).         (3.8)
```

Write `k_h=q_h d+s_h`, `0<=s_h<d`.  Its Smith exponent multiset is exactly

```text
E=multiset_union_h
  ({q_h repeated d-s_h},{q_h+1 repeated s_h}).    (3.9)
```

If `e_1<=...<=e_N` is the sorted list, the actual rank-`r` exterior content
is

```text
mu_blk(r)=sum_(j=1)^r e_j                         (3.10)
         =min_(sum_h m_h=r, 0<=m_h<=d)
            sum_h [m_h q_h+max(0,m_h+s_h-d)].
```

Thus the independent `h`-blocks do accumulate; (3.10), not a shared-domain
horizontal or vertical concatenation, is the relevant invariant.  Exact
sample values are:

| `(A,B,T)` | `N` | `r=N-T` | `mu_blk(r)` | `v_p(det D)` |
|---|---:|---:|---:|---:|
| `(1,2,3)` | 6 | 3 | 2 | 5 |
| `(2,2,4)` | 9 | 5 | 4 | 9 |
| `(2,3,6)` | 12 | 6 | 6 | 15 |
| `(9,9,18)` | 100 | 82 | 99 | 135 |

## 4. Galois orbit of an actual block Pluecker coordinate

Let `Sigma` be the `d` embeddings of `K` into a normal closure `L`, and let
`G=Gal(L/Q)`.  In embedding coordinates, the rows of the block packet are
labelled by

```text
Omega={(h,sigma):0<=h<H, sigma in Sigma}.
```

For an `r`-subset `S` of `Omega`, put

```text
m_h=|S intersect ({h} times Sigma)|,
beta_S=product_((h,sigma) in S) sigma(alpha)^k_h. (4.1)
```

The Galois group acts transitively on `Sigma`.  Hence each selected
embedding runs through every conjugate exactly `|G|/d` times, and

```text
product_(g in G)|g(beta_S)|
 =p^[(|G|/d) sum_h m_h k_h].                      (4.2)
```

This is the block-diagonal product-formula identity.  In particular every
factor `C^(-k_h)` obtained from a small conjugate is repaid by members of
the same orbit in which that row is the large conjugate.

The exact Smith formula (3.10) satisfies, for every allocation `(m_h)`,

```text
mu_blk(r)
 <=sum_h mu_(m_h)(k_h)
 <=(1/d)sum_h m_h k_h.                            (4.3)
```

The second inequality is (3.5) block by block.  Therefore, even if one
grants the best-case division of every spectral coordinate by the full
common factor `p^mu_blk(r)`, its complete Galois orbit obeys

```text
product_(g in G)|g(beta_S/p^mu_blk(r))|
 =p^[|G|((sum_h m_h k_h)/d-mu_blk(r))] >=1.       (4.4)
```

There is no `C`-dependent surplus in (4.4).

Now let `W` be an integral rank-`r` sublattice of `K^H`, and let
`Delta_S(W)` be its spectral Pluecker coordinate.  If it is nonzero, then

```text
g Delta_S(W)=Delta_(gS)(W) !=0.                   (4.5)
```

Thus a Taylor estimate for one small-labelled coordinate is not a lower
bound for a rational integer.  Its algebraic norm owns the entire orbit
(4.5), including the large-labelled coordinates in (4.2).  Passing between
the integral power basis and these spectral coordinates uses the
Vandermonde matrix, whose squared determinant is `Disc(f)`; passing to the
maximal order replaces part of that cost by the finite index discussed in
Section 2.  Neither change deletes the orbit identity.

For one block, a still sharper diagnostic is available: after the common
rank-`m<d` Smith factor is removed, every eigenvalue using the large root
grows by more than `(15/7)^k`.  That single-block estimate is verified by
the checker, but (4.2)--(4.4), not the single-block argument, is the proof
relevant to the actual `K^H` packet.

On the complete compound space one also has the neutral determinant

```text
det(exterior^r D)
 =det(D)^binom(N-1,r-1),
det(D)=p^[sum_h k_h].                              (4.6)
```

## 5. Ownership conclusion and scope

The direct sum of all small spectral eigenspaces has dimension `H(d-1)`
over the splitting field, but it is not a rational summand of `K^H`.  A
rational vector whose large coordinate vanishes in every block has
`sigma_lambda(x_h)=0` for every `h`; injectivity of the field embedding
forces every `x_h=0`.  A rational wedge can have a nonzero small-only
Pluecker coordinate, but (4.5) shows that the coordinate is algebraic and
its Galois owner necessarily includes the large conjugates.

Consequently the following implication is invalid on the actual block
packet:

```text
common p^mu_blk(r) Fitting divisor
 + Taylor smallness at the d-1 small conjugates
 => a strict all-place determinant inequality.    (5.1)
```

Equations (4.2)--(4.4) show that the proposed inputs give a neutral or
positive Galois-orbit product, not the required strict negative exponent.
This is a no-go for the **automatic bridge as stated**, not for every future
use of the Pisot field.  A construction that gives an additional estimate
on the large-labelled conjugate coordinates, or a genuinely new
non-algebraic pairing whose all-place owner is proved separately, remains
open.

## 6. Precise remaining interface

The Pisot field can remain an auxiliary device only after adding a new
same-object large-place theorem.  Such a theorem would have to do all of
the following:

```text
LargePlacePisotCanceller(K^H,alpha,W,(k_h)):
  controls the complete Galois orbit of each used Pluecker coordinate;
  retains the p^mu_blk(r) divisibility on the same integral wedge;
  charges the power-order/maximal-order index at every other prime;
  produces a strict gain beyond the neutral lower bound (4.4).
```

No existing step in the candidate supplies this interface.  Accordingly
the block-diagonal restriction-of-scalars replacement is a no-go **as the
stated automatic Fitting-plus-small-Taylor bridge**, while a Pisot layer plus
a genuinely new large-place/Galois-orbit canceller remains open.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_eisenstein_pisot_restriction_scalars.py
```

The checker verifies the discriminant formula, root annuli, companion
characteristic polynomial, exact local Smith spectra, all rank-`r`
determinantal valuations in audited samples, compound determinant formula,
the normalized one-block mixed-place growth bound, the actual block-diagonal
Smith accumulation and rank-`r` valuation, the Galois-orbit exponent
inequality, and the nonmaximal quadratic power-basis example.
