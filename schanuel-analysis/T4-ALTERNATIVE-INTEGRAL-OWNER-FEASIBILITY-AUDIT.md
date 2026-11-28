# Alternative integral owners for the T4 jet kernel

Date: 2026-11-28

## 0. Verdict

Three genuine owner changes were compared against all required interfaces:

1. divided additive coordinates `Z^i/i!`;
2. the best-behaved divided Newton coordinate `(X-1)^j/j!`;
3. a jet-Smith transverse saturation or equivalent Smith-dual metric.

The second is the only candidate whose shift action, ordinary-coefficient
return, and one-vector norm comparison all cost `exp(o(N))`.  An exact
Smith--Gram calculation is therefore given for it.  Nevertheless, all three
fail the current full-transverse-span target.

The reason is stronger than a basis-dependent congruence.  Let `V` be the
same rational polynomial contact space and let `Qv subset V` be any rational
line with `ell(v)=partial_XP_v(0,1)!=0`.  Its unique primitive representative
`v_prim` in the ordinary monomial lattice satisfies

```text
prod_(p<T) p divides ell(v_prim),
log H([v])=log ||v_prim||_infty
 >=theta(T)-O(log B)=Omega(T).                       (0.1)
```

This is the standard projective/adelic height of the polynomial line.  It is
invariant under rational coordinates.  A divided or Smith owner can move the
primorial between the Archimedean coefficient norm, coefficient
denominators, and finite-place return indices, but cannot reduce their
adelic sum while returning to the same polynomial line and the Roy
coefficient height.

```text
SAME_POLYNOMIAL_TRANSVERSE_LINE_HEIGHT_LOWER_BOUND:  Omega(T)
SAME_POLYNOMIAL_ADELIC_OWNER_CHANGE_CANNOT_ESCAPE:   PROVED
DIVIDED_Z_OWNER_FEASIBILITY:                         FALSE
DIVIDED_NEWTON_X_OWNER_FEASIBILITY:                  BEST_OF_THREE_BUT_FALSE
JET_SMITH_DUAL_OWNER_FEASIBILITY:                    FALSE_WITH_CURRENT_RETURN
SELECTED_EXACT_SMITH_GRAM_CANDIDATE:                 DIVIDED_NEWTON_X
NEWTON_X_SMALL_SMITH_TRANSVERSE_GCD:                 5
NEWTON_X_SMALL_SOURCE_LATTICE_SATURATED:             TRUE
NEWTON_X_SHIFT_INTEGRAL_AND_BOUNDED:                 TRUE
NEWTON_X_ORDINARY_RETURN_ACTIVE_COST:                o(N)
NEWTON_X_LONG_PRIME_INTERVAL_OBSTRUCTION:            Omega(T)
TRUE_ESCAPE_REQUIRES_NEW_AUXILIARY_FUNCTION_SPACE:   TRUE
FULL_TRANSVERSE_SPAN_WITH_SUBCRITICAL_HEIGHT:         FALSE_IN_SAME_POLYNOMIAL_SPACE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Typed feasibility table

| Interface | `Z^i/i!` owner | `(X-1)^j/j!` owner | Smith-dual/weighted owner |
|---|---|---|---|
| Ordinary polynomial owner | rational; clear `(m-1)!` | rational; clear `B!` | rational saturation has denominator divisible by `g` |
| Return cost | `log((m-1)!)=N^(6/5+o(1))`, supercritical | `log(B!)=N^(3/5+o(1))`, subcritical | `log g=Omega(T)`, supercritical |
| Integral jet rows | `binom(h,i)j^(h-i)` | `(h)_i S(h-i,j)` | integral only after retaining Smith diagonal |
| Prime-row effect | primes `m<=p<T` survive | primes `max(m,B)<p<T` survive | removed at infinity, reappears in Smith denominator/finite return |
| `X` multiplication | integral isometry in spectral index | `X eta_j=eta_j+(j+1)eta_(j+1)` | generally not integral across Smith-weighted windows |
| Shift cost | exact | `O(B)` per step, total `exp(O(B log B))` | no uniform subcritical bound |
| Arch metric | diagonal weights `1/(i!)^2`; inverse distortion `m!` | explicit rational Gram; inverse distortion `exp(O(B log B))` | chosen to hide `g`, so comparison with Roy metric costs `g` |
| Covolume | computable but not same as raw Euclidean owner | exact kernel Gram is computable | transverse covolume divided by `g`, with matching finite index |
| Ordinary-jet finite return | factorial `(m-1)!` | factorial `B!` | Smith factor `g` |
| Roy same-object zero estimate | loses `Omega(m log m)` | compatible up to `o(N)` before primorial | loses `Omega(T)` unless a new adelic return theorem is proved |
| Final status | no-go | closest candidate, still no-go | formal redistribution, not an escape |

Here `S(n,j)` denotes a Stirling number of the second kind and
`eta_j=(X-1)^j/j!`.  Literal falling-factorial Newton polynomials
`binom(X-1,j)` have an integral multiplication law but rational ordinary-jet
rows; the divided Taylor--Newton variant used above is the more favorable
choice for this problem.

## 2. Coordinate-invariant projective-height no-go

The raw contact equations define a rational subspace of the ordinary
monomial polynomial space.  Fix a rational line `l=Qv` in it and choose its
primitive integral monomial representative `v_prim`.  For every prime
`p<T`, the raw derivative row `p` is congruent modulo `p` to

```text
ell(c)=sum_j j c_(0,j).                              (2.1)
```

Thus `p|ell(v_prim)`.  If the line is transverse-active, this integer is
nonzero, and

```text
prod_(p<T)p
 <=|ell(v_prim)|
 <=B(B+1)/2 ||v_prim||_infty.                        (2.2)
```

For a primitive integral vector, the absolute logarithmic projective height
is exactly

```text
h([v])=log max_k |(v_prim)_k|.                       (2.3)
```

Equations (2.2)--(2.3) prove (0.1).  If a rational basis writes the same
line with small Archimedean coordinates, its denominators contribute the
missing amount at finite places.  This is precisely the product-formula
invariance of (2.3), not a heuristic statement about condition numbers.

Any rational family spanning the full contact kernel contains a
transverse-active line because `ker ell` has codimension one.  Therefore no
same-polynomial owner can provide a full spanning family in which every
line has height `exp(o(N))`, since `T=N^(27/20+o(1))`.

There are only two structural exits:

```text
replace the polynomial auxiliary-function space by a genuinely different
space whose primitive projective height is not (2.3); or
avoid requiring full transverse span and prove that the final Roy consumer
factors through ker ell.                              (2.4)
```

The second option contradicts the current full-kernel Toeplitz target and
would require a new consumer theorem.

## 3. Candidate 1: divided additive owner

Use

```text
gamma_i=Z^i/i!,  0<=i<m.                            (3.1)
```

The ordinary derivative jet matrix becomes integral:

```text
A_Z[h;i,j]=binom(h,i) j^(h-i).                       (3.2)
```

For every prime `m<=p<T`, all available `1<=i<m` satisfy
`binom(p,i)=0 mod p`, while `j^p=j mod p`.  Hence row `p` again equals
`ell` modulo `p`.  Since `m=o(T)`, the product of primes in `[m,T)` still
has logarithm `Theta(T)`.

The basis is an integral isometry under spectral shift, but returning a
general divided-additive polynomial to ordinary integral coefficients needs
the common factor `(m-1)!`.  Its logarithm is
`N^(6/5+o(1)) log N`, already larger than the permitted `o(N)` loss.  The
ordinary coefficient Gram is diagonal with weights `1/(i!)^2`, so declaring
the divided coordinates Euclidean merely hides the same factorial in the
metric comparison.  This candidate fails independently at both the return
and long-prime interfaces.

## 4. Candidate 2: divided Newton owner

Put `Y=X-1` and

```text
eta_j=Y^j/j!,  0<=j<=B.                             (4.1)
```

This has the favorable exact identities

```text
X eta_j=eta_j+(j+1)eta_(j+1),
[d^h/dZ^h] eta_j(e^Z)=S(h,j).                       (4.2)
```

Consequently its jet matrix is the integral matrix

```text
A_X[h;i,j]=(h)_i S(h-i,j).                          (4.3)
```

Multiplication by `X` is integral and has one-step norm `O(B)`, so all
allowed shifts cost `exp(O(B log B))=exp(o(N))`.  Clearing ordinary
coefficient denominators costs `B!`, also `exp(o(N))`.  The triangular
change to the ordinary `X^j` basis and its inverse have logarithmic operator
norm `O(B log B)`, so the Arch metric comparison is likewise subcritical.

Nevertheless, for a prime `p>max(m-1,B)`,

```text
(p)_i=0 mod p for i>=1,
S(p,j)=0 mod p for 1<j<p,
S(p,1)=1.                                           (4.4)
```

Thus row `p` of (4.3) is the single coordinate `c_(0,1)`, which is exactly
`partial_XP(0,1)`.  The primes in `(max(m,B),T)` have logarithmic product
`Theta(T)` at the active scales, so the same transverse obstruction remains.

### 4.1 Exact Smith--Gram example

Take

```text
m=3, B=3, T=6.                                      (4.5)
```

Then `A_X` has shape 6-by-12 and full row rank.  Appending the transverse
row increases rank to seven, and the exact image gcd is

```text
Delta_7([A_X;ell])/Delta_6(A_X)=5.                  (4.6)
```

The six-column integer kernel basis emitted by the checker is saturated:
all its nonzero Smith factors are one.

Let `H_X` map divided Newton coordinates to ordinary monomial coordinates.
For `B=3`,

```text
H_X = [[1,-1, 1/2,-1/6],
       [0, 1,-1,   1/2],
       [0, 0, 1/2,-1/2],
       [0, 0, 0,   1/6]],
det(H_X^t H_X)=1/144.                                (4.7)
```

For the saturated kernel basis `K`, exact Gram determinants are

```text
det(K^t K)=7325339,
det(K^t (H_X^t H_X tensor I_3) K)=1188043/243.      (4.8)
```

The squared norm of the projected Smith-dual transverse functional is

```text
6015/318493       in divided-coordinate Euclidean metric,
3486/40967        in ordinary-coefficient metric.   (4.9)
```

This small example confirms that the owner and ordinary Gram are genuinely
different while the Smith gcd five survives both metrics.

## 5. Candidate 3: Smith-dual weighted owner

Let `g` be the transverse image gcd.  One can enlarge the raw kernel by
adjoining `v/g`, where `ell(v)=g`, or equivalently choose an Arch metric
that multiplies the short dual direction by `g`.  Algebraically this removes
the primorial from the selected Arch coordinate.

It does not remove it from the same polynomial object:

* the enlarged lattice contains ordinary coefficient denominators `g`;
* returning to a primitive ordinary polynomial has finite index at least
  `g`;
* a metric-only repair differs from the Roy coefficient metric by condition
  number at least `g` in the transverse direction;
* Smith bases depend on `(m,B,T)` and need not intertwine adjacent-window
  multiplication by `X`; after diagonal weighting, the conjugated shift can
  acquire denominator and norm `g`.

Since `log g=Omega(T)`, every one of these unresolved comparisons is
supercritical.  The covolume gain from dividing one direction by `g` is real
but does not compensate its projective/adelic return height.  This candidate
would become meaningful only with a new same-object adelic zero estimate
that accepts the Smith owner without returning to ordinary polynomial
height; no such interface is currently proved.

## 6. Consequence

Among the three owners, divided Newton is structurally the cleanest, but the
coordinate-invariant line-height theorem proves that no rational change of
owner inside the same polynomial space can close the current full-span
gate.  Work should therefore stop optimizing bases for this raw auxiliary
space and instead test the two exits in (2.4).

## 7. Reproduction

Run

```powershell
python computations/check_t4_alternative_integral_owner_feasibility.py
```

The checker verifies both long-prime row congruences, divided-Newton shift
integrality, the exact small Smith gcd and saturation, both Gram
determinants, both projected-dual norms, and the active return exponents.
