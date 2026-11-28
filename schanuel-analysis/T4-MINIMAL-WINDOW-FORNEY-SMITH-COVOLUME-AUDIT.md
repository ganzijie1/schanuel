# T4 minimal-window Forney--Smith covolume audit

Date: 2026-11-28

## 0. Verdict

Let `J=J_(m,R,T)` be the literal ordinary-derivative jet matrix

```text
J[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<m, 0<=j<R,
```

at the minimal overlapping reconstruction width

```text
R=ceil(T/m)+1,       n=mR,       e=n-T.
```

Write `T=mq+s`, `0<=s<m`.  Then `m<=e<2m`, and, as `q -> infinity`,
the saturated literal kernel

```text
L_R=ker(J) intersect Z^n
```

satisfies the strict lower bound

```text
log covol(L_R) >= c m^2 q = Omega(mT),              (0.1)
log covol(L_R)/e >= c' T.                           (0.2)
```

The proof uses ratios of two explicit maximal confluent minors.  If
`Delta_T(J)` is the gcd of all maximal minors, exact Cauchy--Binet gives

```text
covol(L_R)^2=sum_(|I|=T) (det J_I/Delta_T(J))^2.    (0.3)
```

The common Smith divisor cancels from every ratio.  For a central node
`j=floor(q/2)`, the chosen normalized Pluecker coordinates have ratio

```text
binom(q,j)^(m^2)                                    if s=0,       (0.4)
binom(q,j)^(m^2) ((q+1)/(q+1-j))^(ms)              if 0<s<m.     (0.5)
```

Both factors in (0.5) are at least one.  Thus no near-square Smith
cancellation can remove the central-binomial growth.

Consequently every integral family which rationally spans `ker_Q(J)`
contains a vector `k` with

```text
log ||k||_2 >= log covol(L_R)/e = Omega(T).          (0.6)
```

At the active scale `T=N^(27/20+o(1))`, (0.6) is not `o(N)`.  Therefore a
short primitive Forney basis, or any redundant integral rational spanning
frame confined to this minimal window, is impossible.  This is a lower
bound from exact saturated Pluecker coordinates, not a Gram upper bound
misused in the opposite direction.

```text
SATURATED_KERNEL_COVOLUME_EQUALS_PRIMITIVE_PLUECKER_NORM: PROVED
MINIMAL_WINDOW_CENTRAL_MINOR_RATIO:                       PROVED
SMITH_GCD_CANCELS_CENTRAL_MINOR_RATIO:                    FALSE
MINIMAL_WINDOW_LOG_COVOLUME_OVER_RANK_OMEGA_T:             PROVED
MINIMAL_WINDOW_LOG_COVOLUME_O_mN_AT_ACTIVE_SCALE:          FALSE
MINIMAL_WINDOW_EXP_oN_INTEGRAL_RATIONAL_FRAME:             IMPOSSIBLE
LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:               OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                        OPEN
SCHANUEL_PROVED:                                            FALSE
```

## 1. Exact saturated Pluecker norm

Let `g=Delta_T(J)` be the gcd of the `T x T` minors.  Since `J` has full
row rank, its row lattice has saturation index `g`, and the standard
kernel/image covolume identity gives

```text
covol(L_R)=sqrt(det(JJ^t))/g.                         (1.1)
```

Cauchy--Binet expands the numerator:

```text
det(JJ^t)=sum_(|I|=T) det(J_I)^2.                    (1.2)
```

Dividing (1.2) by `g^2` proves (0.3).  Hence the vector

```text
p_I=det(J_I)/g
```

is the primitive integral Pluecker vector of the saturated row lattice,
and `covol(L_R)=||p||_2`.  In particular, for any two nonzero minors,

```text
covol(L_R)>=max(|p_I|,|p_K|)>=|det J_K/det J_I|      (1.3)
```

whenever the final ratio is at least one: `|p_I|` is a positive integer
and `p_K/p_I=det J_K/det J_I`.  This is why an arbitrarily large common
Smith factor cannot help here.

## 2. The two explicit maximal minors

For initial derivative multiplicities `a_0,...,a_(R-1)` with
`0<=a_j<=m` and `sum a_j=T`, the ordinary confluent Vandermonde formula is

```text
|D(a)|=
 prod_j prod_(i=0)^(a_j-1) i!
 prod_(j<k)(k-j)^(a_j a_k).                          (2.1)
```

Every determinant used below is therefore nonzero.

### 2.1 Divisible case `s=0`

Here `T=mq` and `R=q+1`, with nodes `0,...,q`.  Let `D_j` select all `m`
derivative columns at every node except `j`.  The factorial factors cancel
from `D_j/D_0`.  Writing the full node Vandermonde and removing the factors
incident with the omitted node gives

```text
D_j/D_0
 =[prod_(k=1,k!=j)^q k/|k-j|]^(m^2)
 =binom(q,j)^(m^2).                                  (2.2)
```

This proves (0.4).

### 2.2 Remainder case `0<s<m`

Now `R=q+2`, with nodes `0,...,q+1`.  At the last node `q+1`, select the
initial `s` derivative columns.  Among nodes `0,...,q`, select all `m`
columns except at one omitted node `j`; call the resulting determinant
`D_j`.  Comparing with omission of node zero gives

```text
D_j/D_0
 =binom(q,j)^(m^2)
  ((q+1)/(q+1-j))^(ms).                              (2.3)
```

The second factor records the interaction with the partial last node and
is at least one.  Formula (0.5) follows.

## 3. Quantitative lower bound

Take `j=floor(q/2)`.  The elementary estimate

```text
binom(q,floor(q/2))>=2^q/(q+1)                      (3.1)
```

and (1.3), (2.2)--(2.3) give

```text
log covol(L_R)
 >=m^2[q log 2-log(q+1)].                            (3.2)
```

For `q>=6`, the bracket is at least a fixed positive multiple of `q`.
Since `T=mq+s`, `s<m`, and the active regime has `q=T/m -> infinity`,

```text
log covol(L_R)=Omega(m^2 q)=Omega(mT).              (3.3)
```

Also

```text
e=m                         if s=0,
e=2m-s<2m                  if 0<s<m,
```

so division by `e` proves (0.2).  With

```text
m=N^(6/5+o(1)),       T=N^(27/20+o(1)),
```

the lower bound in (3.3) has principal power `51/20`, while `mN` has power
`11/5=44/20`.  Thus `log covol(L_R)=o(mN)` is false, not merely unproved.

## 4. Why every integral spanning frame pays the cost

Let `k_1,...,k_e in L_R` be rationally independent.  Their integral span is
a finite-index sublattice of `L_R`, hence

```text
||k_1 wedge ... wedge k_e||_2
 =[L_R:sum Z k_a] covol(L_R)>=covol(L_R).            (4.1)
```

Hadamard then yields

```text
prod_a ||k_a||_2>=covol(L_R),
max_a log ||k_a||_2>=log covol(L_R)/e.               (4.2)
```

Any integral rational spanning family, however redundant, contains `e`
rationally independent members.  Equations (0.2) and (4.2) prove (0.6).
Primitivity of individual vectors does not change the argument.

This rules out precisely the proposed local mechanism.  It does not refute
the larger half-window construction: there the kernel rank is of order
`mW`, so a large determinant can be distributed among many more directions.
The unresolved task remains elimination of the exceptional state left by
that genuinely redundant construction.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_minimal_window_forney_smith_covolume.py
```

The checker verifies (0.3) with exact Smith gcds in small literal examples,
both minor-ratio formulae, the confluent determinant formula, the wedge
lower bound, all exponent comparisons, and all status markers.

