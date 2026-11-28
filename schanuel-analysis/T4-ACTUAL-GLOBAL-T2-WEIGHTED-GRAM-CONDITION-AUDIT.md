# Actual global T2 weighted Gram: condition-number and assembly audit

Date: 2026-11-27

## 1. Verdict

The expression

```text
log kappa(G_T2,N,p)=o(N^u)
```

is not presently a theorem to prove about an emitted matrix.  The actual
global Gram `G_T2,N,p` is still unconstructed.  The corpus contains a local
45-dimensional moving-fibre Gram and an abstract adjacent-window assembly,
but no linear assembly from the actual stabilized T2 source to those fibres.
In fact, the current raw coefficient-to-Pluecker route is quadratic and
cannot be that assembly map.

Even after forgetting this type obstruction, polynomial condition numbers of
all local fibre Grams do not imply a polynomial, or even subexponential,
condition number for the assembled Gram.  A quantitative frame bound for the
stacked assembly and a normalization of the invisible-kernel complement are
independent missing hypotheses.

The exact rank-one Roy shear spectrum therefore gives a conditional result
only.  Once a global Gram exists, the shear adds no new asymptotic gate:

```text
log distortion <= log kappa(G_T2,N,p)
                  + 2 log(1+||v_N||) + O(1).
```

At present `tau_N` in the exact shear formula is itself not instantiated on
the actual T2 consumer.

```text
LOCAL SEVEN-LAYER WEIGHT SCALE                      RECONSTRUCTED
ABSTRACT ADJACENT-WINDOW GRAM                       TYPED AND POSITIVE
ACTUAL STABILIZED-SOURCE ASSEMBLY MAP               MISSING
ACTUAL GLOBAL G_T2,N,p                              NOT TYPED
LOCAL KAPPA BOUNDS IMPLY GLOBAL KAPPA BOUND         FALSE
RANK-ONE SHEAR CREATES AN ADDITIONAL METRIC GATE    FALSE, CONDITIONALLY
ACTUAL WEIGHTED COMMONROY CONSUMER                  OPEN
SCHANUEL PROVED                                     FALSE
```

## 2. The three distinct metric objects

### 2.1 Local moving fibre

In the ten-dimensional flag chart the vector exponents are

```text
w=(0,1,2,3,-1,0,1,2,3,2).
```

The local moving basis is

```text
F_(j,m)=S_m diag(j^w),
Lambda45_(j,m)=wedge^2 F_(j,m) Z^45,
```

and the positive exterior Gram is

```text
G45_(j,m)=(wedge^2 F_(j,m))^(-T)
           (wedge^2 F_(j,m))^(-1).                  (2.1)
```

The pairwise vector exponents range from `-1` to `6`, so the diagonal Gram
exponents range from `-2` to `12`.  Consequently the `j`-part of the local
coordinate condition number is at most a fixed multiple of `j^14`; the
fixed-dimensional rational mode family contributes only polynomial height.
If `j,m` have polynomial height in `N`, this gives local logarithmic cost
`O(log N)`.  It does not give a Gram on the growing coefficient source.

### 2.2 Abstract adjacent-window source

For abstract fibre states `V_0,...,V_n`, transfers `T_k`, residual
coordinates, and an invisible summand `H`, the emitted theorem defines

```text
z_0=c,
z_(k+1)=T_k z_k+r_(k+1),
A_n(c,r_1,...,r_n,h)=(z_0,...,z_n).
```

With `G_W=diag(G_0,...,G_n)` and a positive form `H_+` on the invisible
summand,

```text
G_F=A_n^T G_W A_n+K,
K=diag(0,...,0,H_+),                                 (2.2)
```

is a correctly typed positive Gram on this displayed abstract source.  This
theorem does not identify the displayed residual coordinates with the actual
T2 coefficient source.

### 2.3 Actual stabilized source

The desired object would require a based linear map

```text
A_(N,p):F_T2,N,p -> direct_sum_(visited cells) Lambda45_(j,m)
```

and a complement factor `C_(N,p)` such that

```text
ker A_(N,p) intersect ker C_(N,p)=0,
G_T2,N,p=A_(N,p)^T G_W,N,p A_(N,p)+C_(N,p)^T C_(N,p). (2.3)
```

Neither map in (2.3) has been emitted on the actual source.  More strongly,
the currently available seven-layer state is a Pluecker state `x wedge y`,
quadratic in a pair of raw vector-state generators.  It cannot be a linear
observation of the raw coefficient source.  A based linearized exterior
resolution and a positive transverse complement are required before (2.3)
is even a typed definition.

Thus the symbol `kappa(G_T2,N,p)` currently has no matrix argument on the
actual stabilized object.  It must not be replaced by the condition number
of one local 45-dimensional fibre.

## 3. Exact global frame criterion

Suppose a future provider supplies (2.3).  Choose `H_W^(1/2)` and put

```text
B_(N,p) = [ H_W^(1/2) A_(N,p) ]
          [ C_(N,p)             ].                  (3.1)
```

Then exactly

```text
G_T2,N,p=B_(N,p)^T B_(N,p),
kappa_2(G_T2,N,p)
 = (sigma_max(B_(N,p))/sigma_min(B_(N,p)))^2.        (3.2)
```

Therefore the needed and sufficient quantitative datum is a joint frame
estimate on the same actual source:

```text
alpha_(N,p)||x||^2
 <= ||A_(N,p)x||^2_(G_W,N,p)+||C_(N,p)x||^2
 <= beta_(N,p)||x||^2,                              (3.3)
```

with

```text
log(beta_(N,p)/alpha_(N,p))=o(N^u).                 (3.4)
```

Positivity proves only `alpha_(N,p)>0` at each finite parameter.  It gives no
asymptotic lower bound.  Local eigenvalue bounds on `G_W` control one factor
in (3.1), but do not control the singular values of `A_(N,p)` or the scale of
`C_(N,p)`.

## 4. Two exact no-go examples

First take a perfectly conditioned local metric `G_W=I` and no invisible
kernel.  For

```text
A_q=diag(1,1/q),
G_q=A_q^T A_q=diag(1,1/q^2),
```

the local metric has condition number one while `kappa(G_q)=q^2`.  The
assembly singular value, not the fibre metric, owns the loss.

The same failure occurs inside the residual recurrence even when every
diagonal residual block is the identity.  In scalar fibres, set every
transfer equal to `2`.  The visible assembly is unit lower triangular with

```text
(A_n)_(k,l)=2^(k-l),  l<=k.
```

All local Grams are `1` and `det A_n=1`, but

```text
lambda_max(A_n^T A_n)
 >= ||A_n e_0||^2
  = sum_(k=0)^n 4^k
  = (4^(n+1)-1)/3.                                  (4.1)
```

Since `det(A_n^T A_n)=1`, its least eigenvalue is at most one, hence its
condition number is at least the right side of (4.1).  Thus local condition
one is compatible with exponential global conditioning in the number of
windows.  The cap-to-bottom defect telescope or an equivalent orbitwise
frame theorem is essential.

Second, keep the visible map fixed:

```text
A=(1 0),
C_q=(0 1/q).
```

Then `ker A intersect ker C_q=0`, but

```text
A^T A+C_q^T C_q=diag(1,1/q^2).                      (4.2)
```

The abstract positivity criterion holds for every `q`, while the condition
number is arbitrary.  Therefore the phrase "positive on the invisible
kernel" must be supplemented by a quantitative normalization of that
positive complement.

## 5. Rank-one shear after the global Gram exists

For the Roy-adapted elementary target shear

```text
P=I+e_0 v^T,  v_0=0,
G'=P^T G P,
```

the exact generalized spectrum of `(G',G)` consists of unit eigenvalues and
one reciprocal pair

```text
lambda_+-=((sqrt(tau^2+4)+-tau)/2)^2,
tau^2=(e_0^T G e_0)(v^T G^(-1)v).                   (5.1)
```

It follows that

```text
log lambda_+=2 asinh(tau/2)
 <= log kappa_2(G)+2 log(1+||v||_2)+O(1).            (5.2)
```

This is sharp enough for the intended asymptotic consumer.  The non-split
extension audit already controls the selected cocycle height.  Hence, if
(3.4) is proved for the future actual Gram, the shear contributes only a
subcritical extra cost.  If the metric is transported functorially, it is an
exact isometry and contributes no comparison loss at all.

Conversely, (5.1) exposes why the missing global lower frame bound cannot be
ignored.  With `G_q=diag(1,q^(-2))` and `v=e_1`, one has `tau^2=q^2`; a fixed
integral shear has unbounded distortion solely because the source metric has
a weak direction.

The exact identities `lambda P=h`, `PE=E`, and `PMx=3E iff Mx=3E` remain
valid.  The owner `a=3` is not charged a second time.  This algebraic closure
does not manufacture (2.3).

## 6. What would close the actual consumer

A successful provider must emit, on one based object:

```text
1. a linearized exterior source receiving the actual stabilized T2 source;
2. the complete visited-fibre assembly, including caps and rank-28 defect;
3. a based complement factor C, with its scale fixed;
4. the joint frame estimate (3.3)--(3.4);
5. based endpoint maps S,T,J,F and the pullback
       G_actual=S^T G_T2 S;
6. the weighted SKI cross-term bound on that same pulled-back Gram.
```

The local exponent `14`, integral lattice transport, determinant-line
telescope, and rank-one shear spectrum are reusable inputs.  None of them
alone supplies the missing global coercivity.

## 7. Exact checker

Run

```powershell
python computations/check_t4_actual_global_t2_weighted_gram_condition.py
```

The checker verifies the local exponent ledger, both local-to-global
counterexamples, exponential conditioning of the scalar adjacent-window
recurrence, the joint frame identity, exact pullback transport, and the
rank-one shear polynomial in a weak weighted direction.  It also checks the
existing reports for the explicit missing-object declarations.

