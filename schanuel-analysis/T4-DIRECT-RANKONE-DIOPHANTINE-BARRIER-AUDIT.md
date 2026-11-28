# T4 direct rank-one Diophantine barrier audit

Date: 2026-11-28

## 0. Verdict

For the literal mesoscopic jet matrix

```text
J[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<m, 0<=j<W,
```

the rank-one problem has an exact theta-free formulation.  If
`p_a(x)=sum_(h<T) a_h x^h`, then

```text
lambda_1(L^dual)^2
 =inf_(y in Z^(mW), [y]!=0) inf_(a in R^T)
   sum_(j<W) sum_(i<m) |y_(i,j)-p_a^(i)(j)|^2.       (0.1)
```

The inner minimizer is `a=(JJ^t)^(-1)Jy`, so (0.1) is exactly the
Christoffel projection norm, not a comparison estimate.  Thus the desired
rank-one bound is a simultaneous near-integrality theorem for the first `m`
derivatives of a degree-`<T` real polynomial at `W` consecutive integers.

There is also a direct sufficient criterion.  If `k_1,...,k_d` are any
integral vectors which form a rational basis of `ker J`, then

```text
lambda_1(L^dual) >= 1/max_r ||k_r||_2.              (0.2)
```

Indeed a nonzero class `y` has `k_r^t y` a nonzero integer for some `r`,
while `k_r^t y=k_r^t Pi_L y`.  This criterion genuinely bypasses full-dual
theta, but the two canonical ways to construct the `k_r` do not have the
required height.

First, in the falling-factorial basis the forward difference is `Delta` and,
on polynomials of degree `<T`,

```text
D=log(1+Delta)
 =sum_(k=1)^(T-1) (-1)^(k-1) Delta^k/k.            (0.3)
```

The common denominator of this matrix is exactly
`lcm(1,...,T-1)`, whose logarithm is `Theta(T)`.  At the active scale
`T=N^(27/20+o(1))`, clearing (0.3) is supercritical; it cannot yield an
`exp(-o(N))` defect.  Truncating (0.3) is not legitimate for (0.1), because
the omitted powers act nontrivially on degree-`<T` polynomials.

Likewise, replacing the literal raw derivative coordinates by Hasse
derivatives is the diagonal map `p^(i) -> p^(i)/i!`.  Through order `m-1`
its exact common denominator is `(m-1)!`, with logarithm
`Theta(m log m)=N^(6/5+o(1))`, also supercritical.  Product-formula or Smith
cancellation would have to be proved on the same lattice before this change
of coordinates could be used at no cost.

Second, the canonical residue basis has a literal boundary layer.  In its
highest principal-part coordinate, clearing endpoint factorials produces

```text
(binom(W-1,j)^m)_(0<=j<W).                          (0.4)
```

This vector is primitive and has height at least
`(2^(W-1)/W)^m`.  Its logarithmic height is `Omega(mW)`, with active power
`7/4`.  Even restricting to the minimal `r+1` node interpolation chart,
`r=ceil(T/m)`, leaves logarithmic height `Omega(mr)=Omega(T)`, again with
power `27/20`.  Consequently (0.2) applied to the raw residue basis is also
supercritical.

These are strict barriers to two specified direct methods, not a
counterexample to active near-semistability.  A finite consecutive confluent
window does violate exact semistability, but no active asymptotic family with
defect non-`o(N)` is proved.  A successful direct proof must therefore show
an integral reduction/cancellation which lowers the last rational-kernel
basis norm from the raw `exp(O(T))` or `exp(O(mW))` scale to

```text
max_r log ||k_r|| <= log(covol(L))/d+o(N)
                   =N^(19/20+o(1))+o(N),            (0.5)
```

or prove (0.1) by a jet-specific inverse theorem without clearing the
falling-factorial denominators.

```text
DIRECT_DIOPHANTINE_ENERGY_IDENTITY:                 PROVED
RATIONAL_KERNEL_BASIS_NORM_CRITERION:               PROVED
FALLING_FACTORIAL_FULL_ORDER_DENOMINATOR:           lcm(1,...,T-1)
RAW_TO_HASSE_DIAGONAL_DENOMINATOR:                  (m-1)!
FALLING_FACTORIAL_CLEARING_IS_SUBCRITICAL:          FALSE
CANONICAL_RESIDUE_BOUNDARY_HEIGHT_IS_SUBCRITICAL:   FALSE
FINITE_EXACT_SEMISTABILITY_COUNTEREXAMPLE:          PROVED
ACTIVE_ASYMPTOTIC_RANK_ONE_COUNTEREXAMPLE:          NOT_PROVED
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact distance identity

Put `L=ker(J) intersect Z^(mW)` and let `Pi_L` be orthogonal projection onto
`ker(J_R)`.  For fixed `y`, ordinary least squares gives

```text
min_a ||y-J^t a||_2^2
 =||[I-J^t(JJ^t)^(-1)J]y||_2^2
 =||Pi_L y||_2^2.                                  (1.1)
```

The coordinate `(i,j)` of `J^t a` is `p_a^(i)(j)`, proving (0.1).  Since
`L` is saturated, the zero classes are exactly
`row_Q(J) intersect Z^(mW)`.  Therefore the exclusion `[y]!=0` in (0.1) is
the literal dual-lattice exclusion.

For (0.2), rational spanning is enough; the displayed vectors need not be a
Smith basis.  If every `k_r^t y` vanished, then `y` would be orthogonal to
`ker J_Q`, hence would lie in `row_Q(J)`.  Otherwise Cauchy--Schwarz gives

```text
1<=|k_r^t y|=|k_r^t Pi_Ly|<=||k_r||_2 ||Pi_Ly||_2.
```

This identifies the exact direct target: a rational kernel basis whose
largest Euclidean norm is close to the geometric-mean dual scale.  Merely
finding many short kernel vectors is insufficient; they must rationally span
the whole kernel.

## 2. Why falling factorials do not yet close it

Write polynomials in the binomial basis.  Then `Delta` is the nilpotent
one-step shift and `exp(D)=1+Delta`.  Nilpotence makes the formal logarithm
finite and proves (0.3) exactly.  Its `k`-th superdiagonal contains
`(-1)^(k-1)/k`, so the common denominator is not just bounded by but equals
`lcm(1,...,T-1)`.

The prime number theorem, or the classical Chebyshev bounds sufficient for
the exponent comparison, gives

```text
log lcm(1,...,T-1)=Theta(T).                        (2.1)
```

Thus the attractive integral property of forward differences does not
transfer to all raw derivatives for free.  The same issue appears in the
opposite direction through `Delta=exp(D)-1`, whose coefficients contain
factorial denominators.  Any proof claiming an integral falling-factorial
normal form must exhibit cancellation in the literal quotient lattice; a
global denominator clearing is quantitatively invalid here.

The Hasse normalization has the parallel exact obstruction.  The diagonal
entries `1/i!`, `0<=i<m`, have common denominator `(m-1)!`; Stirling gives
`log((m-1)!)=Theta(m log m)`.  This does not say that Hasse derivatives are
intrinsically unusable.  It says that changing from the literal Euclidean
raw-derivative lattice and discarding this index changes the theorem.

## 3. Why the raw residue basis does not yet close it

For numerator `S=1`, the highest principal-part coefficient at node `j` is,
up to a fixed derivative factorial and sign,

```text
1/[j!(W-1-j)!]^m.
```

Multiplication by `(W-1)!^m` yields (0.4).  The endpoint entries are one, so
the vector is primitive.  The central entry and
`binom(n,floor(n/2))>=2^n/(n+1)` prove the stated lower bound on its height.
This is an exact boundary effect, not an estimate imported from an unrelated
basis.

The conclusion is limited but decisive: the canonical residue columns cannot
be inserted into (0.2) and advertised as the needed near-semistability bound.
Unimodular reduction among many residue columns might cancel this boundary
growth; proving such a reduction with (0.5) is precisely a new theorem, not a
formal consequence of the residue parametrization.

## 4. Finite counterexample and asymptotic status

For `(m,W,T)=(2,6,4)` and

```text
y=(44,-30,20,-18,7,-9,1,-3,0,0,0,0),
```

exact projection gives

```text
||Pi_L y||^2=416/4825,
covol(L)^2=6991425,
(416/4825)^8 6991425<1.                             (4.1)
```

Hence exact rank-one semistability is false.  This fixed example says nothing
about whether the defect in the active growing family is `o(N)`.  In
particular, neither (2.1), (0.4), nor (4.1) proves an asymptotic counterexample:
they rule out uncorrected proof mechanisms, not the target inequality.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_direct_rankone_diophantine_barrier.py
```

The checker verifies (1.1), the rational-basis criterion on exact jet
matrices, the exact `lcm` denominator of (0.3), the primitive central-binomial
boundary height, the finite counterexample, and all active exponent
comparisons.
