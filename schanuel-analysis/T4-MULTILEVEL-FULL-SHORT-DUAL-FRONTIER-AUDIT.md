# Multilevel full short-dual frontier and deletion budget

Date: 2026-11-28

## 0. Verdict

For

```text
ell_(k,a)(P)=(D^a E^kP)(0,1),
M=max(m,B),
L=intersection_(0<=h<T) ker_Z (D^h at (0,1)),      (0.1)
```

the prime-row congruence gives the denominator

```text
G_(k,a)=log product_(p>M, kp+a<T) p
       =theta(((T-a)/k)^-)-theta(M).                (0.2)
```

The ordinary coefficient numerator satisfies

```text
H_(k,a)=log ||ell_(k,a)||_2
 <=(1/2)log(m(B+1))+a log max(a,1)+(a+k)log B.      (0.3)
```

Consequently a uniform, rigorously certifiable short region has the
asymptotic shape

```text
1<=k<=c_0 T/M,
0<=a<c_1 T/(k log T),                               (0.4)
```

for sufficiently small fixed positive `c_0,c_1`.  Every point in this
region has a dual representative of norm

```text
exp(-Omega(T/k)).                                   (0.5)
```

At the active exponents `M=m`, the frontier has

```text
K_front=T/m=N^(3/20+o(1)),
number of directions=Theta(T),
explicitly certified negative log-slope mass=Omega(T^2/log T). (0.6)
```

The existing multipolynomial Wronskian criterion proves independence of
the whole staircase (0.4), even though `K_front` grows.  It does so by
proving independence of the larger enclosing rectangle.  This is a theorem,
not a row-count heuristic.

Deleting only the first-level prefix `R=m/log N` does not repair the raw
lattice.  It removes an asymptotically negligible fraction of both the
frontier directions and their negative slope mass.  Independent short
directions remain already at `k=1`, and all `k>=2` frontier levels remain.

Deleting the complete staircase has codimension `Theta(T)=o(rank L)`.  Its
certified primorial divisor contribution is `Theta(T^2/log T)`, and the
explicit vectors certify at least that order of negative slope mass, one
logarithm below the active total covolume scale `Theta(T^2)`.  This does
**not** upper-bound the complete Smith image indices or determine the exact
Euclidean determinant of the surviving bulk: extra arithmetic factors and
Gram angles between normalized functionals are not controlled.

```text
CERTIFIED_SHORT_DUAL_FRONTIER:                     k_LE_T_OVER_M__a_LE_T_OVER_k_LOG_T
ACTIVE_FRONTIER_LEVEL_COUNT:                       N^(3/20+o(1))
ACTIVE_FRONTIER_DIRECTION_COUNT:                   Theta(T)
ACTIVE_CERTIFIED_NEGATIVE_SLOPE_MASS_LOWER:        Omega(T^2/log_T)
GROWING_K_FRONTIER_INDEPENDENCE:                   PROVED_BY_WRONSKIAN_ENVELOPE
DELETE_ONLY_LEVEL1_m_OVER_LOGN:                    INSUFFICIENT
FULL_FRONTIER_CODIMENSION_COST:                    Theta(T)_BELOW_ACTIVE_RANK
FULL_FRONTIER_PRIMORIAL_CHARGE:                    Theta(T^2/log_T)_BELOW_TOTAL_COVOLUME
FULL_FRONTIER_COMPLETE_SMITH_CHARGE:               NOT_UPPER_BOUNDED
FULL_FRONTIER_EXACT_BULK_DETERMINANT:              NOT_PROVED_GRAM_ANGLES_MISSING
RECTANGLE_VERSUS_STAIRCASE:                        MUST_NOT_BE_CONFLATED
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact sufficient shortness conditions

For any fixed `epsilon>0`, consider pairs satisfying

```text
a<=epsilon T,
kM<=epsilon T,
H_(k,a)<=epsilon T/k.                              (1.1)
```

The prime number theorem in (0.2) gives, uniformly away from the lower
endpoint,

```text
G_(k,a)
 >=(T-a)/k-M-o(T/k)
 >=(1-2epsilon-o(1))T/k.                           (1.2)
```

The projected ambient vector representing `ell_(k,a)/g_(k,a)`, where
`g_(k,a)=gcd ell_(k,a)(L)`, therefore has

```text
log norm <=H_(k,a)-G_(k,a)
          <=-(1-3epsilon-o(1))T/k.                 (1.3)
```

This is a direct sufficient test.  Outside it, the present estimates are
silent; they do not prove the functional is not short.

At the active scale,

```text
m=N^(6/5+o(1)), B=N^(3/5+o(1)), T=N^(27/20+o(1)),
M=m.                                                (1.4)
```

Choose small fixed `c_0,c_1` and set

```text
K=floor(c_0 T/M),
A_k=floor(c_1 T/(k log T)).                         (1.5)
```

Then `kM<=c_0T`, `a=o(T)`, and

```text
k H_(k,a)
 =O(c_1T)+O(k^2 log B)+o(T).                       (1.6)
```

Uniformly for `k<=K`,

```text
K^2 log B/T <= T log B/M^2=o(1),                  (1.7)
```

so small enough `c_0,c_1` make (1.1) hold throughout the staircase.
The prime mechanism becomes empty once `k>=T/M` because no prime `p>M`
can satisfy `kp<T`.  Thus allowing formal levels all the way to `K=B`
does not enlarge the uniformly certified primorial frontier.

Without fixed safety constants, the more precise informal boundary is

```text
a_max(k) approximately ((T/k)-M)/(C log T),         (1.8)
```

where `C` comes from the numerator estimate.  Formula (0.4) is a
conservative uniform subregion, not a claim of necessity.

## 2. Counting the staircase

Let `Q=sum_(k<=K) A_k`.  Harmonic summation gives

```text
Q=(c_1T/log T)(log K+O(1)).                        (2.1)
```

Since

```text
log(T/m)/log T
 =((27/20)-(6/5))/(27/20)=1/9,                    (2.2)
```

we obtain

```text
Q=(c_1/9+o(1))T=Theta(T)                           (2.3)
```

for fixed safety constants.  The constant is not canonical because it
depends on how much margin is reserved in (1.1); the order `Theta(T)` is.

The certified primorial divisor mass is

```text
sum_(k<=K) sum_(a<A_k) G_(k,a)
 =Theta(T sum_(k<=K) A_k/k)
 =Theta((T^2/log T) sum_(k<=K)1/k^2)
 =Theta(T^2/log T).                                (2.4)
```

The corrections from `a/k`, from the lower prime cutoff `M`, and from the
numerators are smaller or a fixed controlled fraction:

```text
sum A_k M=O(MT)=o(T^2/log T),
sum A_k^2/k=O(T^2/(log T)^2),                      (2.5)
sum H_(k,a)<=epsilon sum T/k.                      (2.6)
```

After choosing the safety constants, the explicit representatives certify a
net negative dual-slope mass of at least order `T^2/log T`.  The actual
negative mass can be larger; no matching upper bound for the full dual
lattice is proved.

## 3. Independence for growing K

The Wronskian theorem applies to the rectangle

```text
1<=k<=K, 0<=a<R_env,
R_env=A_1=Theta(T/log T).                           (3.1)
```

Its explicit criterion is, for all `1<=s<=K+1`,

```text
(T-1)+(s-1)(R_env-1)-s(s-1)/2
 <(m-s+1)(B-K+s).                                  (3.2)
```

For `K=Theta(T/m)=N^(3/20+o(1))`, uniformly in `s`,

```text
left side <=T+KR_env=N^(3/2+o(1)),
right side =mB(1-o(1))=N^(9/5+o(1)).              (3.3)
```

Also `K=o(B)` and `K=o(m)`.  Hence (3.2) holds, and every row in the
enclosing rectangle is independent modulo the base jets.  Every subset,
including the staircase, is independent.  Therefore the `Q=Theta(T)` short
dual classes in Section 2 are genuinely independent.

The rank theorem itself permits substantially larger `K`.  With
`R_env=Theta(T/log T)`, the crude dimension side allows roughly

```text
K << mB log T/T=N^(9/20+o(1)),                     (3.4)
```

subject also to staying away from `B` and `m`.  This is far beyond the
prime-useful `T/m=N^(3/20+o(1))`.  Thus rank is not the limiting resource
on the certified frontier.

## 4. Why deleting only R=m/log N fails

Suppose only

```text
ell_(1,a)=0, 0<=a<R_0,  R_0=m/log N               (4.1)
```

is imposed.  The first frontier level alone has length

```text
A_1=Theta(T/log T),
A_1/R_0=Theta(T/m)=N^(3/20+o(1)).                  (4.2)
```

Thus most certified `k=1` directions remain.  Moreover, growing-`K`
independence proves that every frontier functional with `k>=2` remains
independent after quotienting by the deleted prefix.

The removed negative mass is at most

```text
O(R_0 T)=O(mT/log N),                              (4.3)
```

whereas the full certified mass is `Theta(T^2/log T)`.  Their ratio is
`O(m/T)=N^(-3/20+o(1))`.  Therefore the one-level deletion removes a
vanishing fraction of the obstruction.  The answer is not merely that
`k>=2` causes a residual problem: even the undeleted tail of `k=1` does.

## 5. Complete-frontier budget

Deleting precisely the staircase, rather than its enclosing rectangle,
costs

```text
codimension Q=Theta(T)=N^(27/20+o(1)),             (5.1)
```

against

```text
rank L=N^(9/5+o(1)).                               (5.2)
```

Hence the dimension loss is negligible.  The certified primorial divisor
contribution is

```text
Theta(T^2/log T)=N^(27/10+o(1))/log N,             (5.3)
```

while the active total log-covolume scale is

```text
log covol(L)=N^(27/10+o(1))=Theta(T^2).            (5.4)
```

Thus the known contribution (5.3) is one logarithm below the total covolume
scale.  Spread over the active rank, it is

```text
(T^2/log T)/rank(L)=N^(9/10+o(1))/log N=o(N),      (5.5)
```

so it also lies within an `o(N)` average-slope allowance.

These comparisons are proved scale statements for the explicit primorial
factors, but they do not upper-bound the complete Smith indices and are not
an exact determinant formula for the common kernel.  Individual normalized
dual vectors have controlled norms, and their exterior norm is bounded above
by the product of those norms.  No lower bound on the exterior Gram
determinant is available.  Accordingly:

```text
primorial divisor mass inside the image indices: proved;
complete image-index mass: no upper bound;
certified negative successive-minimum mass lower bound: proved;
exact Euclidean determinant of the surviving bulk: open.             (5.6)
```

Deleting the full enclosing rectangle would be a different and much more
expensive operation: it has `KR_env=T^2/(m log T)` rows and its certified
primorial contribution can reach order `T^2`, rather than `T^2/log T`.
The rectangle is used only to certify independence; the economical deletion
target is the staircase.

## 6. Reproduction

Run

```powershell
python computations/check_t4_multilevel_full_short_dual_frontier.py
```

The checker verifies a finite shortness frontier from the explicit numerator
bound, exact independence of a staircase inside a Wronskian-certified
rectangle, the harmonic direction/mass counts, the insufficiency of the
`m/log N` deletion, and all active exponent comparisons.
