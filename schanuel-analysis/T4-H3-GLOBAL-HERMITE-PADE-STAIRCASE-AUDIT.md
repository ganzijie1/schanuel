# Fourth overrun layer: global Hermite-Pade staircase certificates

Date: 2026-11-28

## 0. Verdict

At `T=M+q+3`, the maximal-difference fan fails over `Z_2`: its unique
coordinate for endpoint `i=0` contains `3/10`.  The literal ordinary-jet
lattice nevertheless has substantially more room.  Exact computations for

```text
4<=q<=8,                 q<=M<=q+2                  (0.1)
```

give equality of the complete Smith invariant-factor lists before and after
adding node `M`.  Thus the endpoint block is absorbed integrally, not merely
2-locally, in all fifteen cases.

An exact HNF-kernel/LLL construction gives short integer certificates for
endpoint order zero.  For `(q,M,T)=(6,6,15)`, one certificate has 24 nonzero
coefficients and maximum absolute coefficient 17.  However, after grouping
by total order `k+r`, it occupies every order from 0 through 9.  It is a
global rectangular Hermite-Pade staircase, not a second fixed-width fan near
the top diagonal.

```text
H3_LITERAL_SMITH_EQUALITY_Q4_TO_Q8:                 VERIFIED
H3_SHORT_INTEGER_ENDPOINT_CERTIFICATES:             VERIFIED
H3_6_6_15_EXPLICIT_CERTIFICATE:                     PROVED
H3_FIXED_WIDTH_MAXIMAL_FAN:                         IMPOSSIBLE
H3_SINGLE_FACTOR_LOCAL_PADE_REPAIR:                 NOT_FOUND
H3_PARAMETERIZED_GLOBAL_STAIRCASE_FORMULA:          OPEN
GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:       OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Same-object certificate extraction

Let `A` be the literal integer ordinary-jet matrix

```text
A[h;(j,r)]=(h)_r j^(h-r),
0<=h<T, 0<=j<M, 0<=r<q.                             (1.1)
```

Compute a row HNF with transformation

```text
H=U A^T.                                             (1.2)
```

The nonzero rows of `H` are an integral basis of the old row lattice and
the zero rows of `H` give an integral kernel basis in the corresponding
rows of `U`.  Solving for the endpoint row `(M^h)_(h<T)` in the HNF basis
produces one affine certificate.  Adjoining a final affine coordinate 1 to
that vector and 0 to every kernel vector, then applying LLL, yields a short
integer certificate whenever an LLL output row has last coordinate `+/-1`.

Every final certificate is checked directly against (1.1).  Hence this
procedure never changes to Hasse jets, divided powers, or a rational proxy.

## 2. The explicit `(6,6,15)` certificate

Rows below are indexed by old node `j=0,...,5`; columns are derivative
orders `r=0,...,5`:

```text
  1    0    0    0    0   0
 -1    4   13    3    0   0
 -1    2  -17   -3   -6   1
  0  -12    0    6    0   4
  1    2   17   -3    6   1
  1    4  -13    3    0   0.                       (2.1)
```

If these entries are `c_(j,r)`, direct integer arithmetic proves

```text
6^h=sum_(j=0)^5 sum_(r=0)^5 c_(j,r)(h)_r j^(h-r),
0<=h<15.                                             (2.2)
```

Thus evaluation at the new node 6 is an integral combination of the old
ordinary derivative functionals on every polynomial of degree below 15.

In the normalized variables, (2.1) is the polynomial relation

```text
y^6 = sum c_(j,r)y^j z^r mod z^15.                  (2.3)
```

Grouping its right side as `sum_n y^n P_n(v)` shows nonzero groups at every
`n=0,...,9`.  Most `P_n` do not contain even one factor `v-1`.  Therefore
this certificate cannot be rewritten as the previously studied collection
of highest finite differences on only the top five diagonals.

## 3. Short-certificate experiment

The same deterministic HNF/LLL construction gives the following endpoint
order-zero sizes.  Each entry is `(support, max absolute coefficient)`:

```text
q=4: M=4 (16,63), M=5 (19,51), M=6 (19,22)
q=5: M=5 (23,39), M=6 (28,35), M=7 (33,29)
q=6: M=6 (24,17), M=7 (31,30), M=8 (42,28)
q=7: M=7 (43,22), M=8 (50,28), M=9 (56,30)
q=8: M=8 (60,30), M=9 (63,30), M=10 (73,33).       (3.1)
```

The small coefficients rule out the interpretation that Smith equality is
being achieved only through enormous accidental Bezout combinations.
They do not reveal a stable coefficient formula: the supports and signs
change with both `q` and `M`.

## 4. Exact local obstruction

For the maximal-difference fan, put `u=1-v`, `w=yv/u`, `t=w-2`, and
`B=y^(M-1)u^(q-1)`.  Its columns are, up to signs, `B w^j`.  Endpoint zero
requires `B y`.  Since

```text
y=3t+3t^2+(6/5)t^3+(3/10)t^4+O(t^5),               (4.1)
```

uniqueness of truncated polynomial coordinates proves that no `Z_2`
combination of `B w^0,...,B w^4` represents it through the fourth overrun
layer.  This remains the exact obstruction to every fixed-width highest
finite-difference construction.

The natural local repair is a logarithmic Pade residual.  The smallest one
is

```text
G=(y^2+6y+6)z-(3y^2+6y)=y^5/30+O(y^6).             (4.2)
```

It supplies one extra factor of 2 in its leading denominator.  But
multiplying it by `u^(q-1)` exceeds the allowed derivative order, while
reducing to `u^(q-2)` spends exactly that factor and gives no improvement
over the maximal fan.  Searches with logarithmic degree up to four show the
same derivative-budget tradeoff.  This explains why the missing carry is
not a single local Pade factor.

The global certificates in Section 3 escape the obstruction by coupling
the whole lower triangular staircase.  A parameterized proof must therefore
describe its saturation, probably through a rectangular Hermite-Pade or
confluent-Vandermonde complex rather than one additional adjacent-diagonal
differential.  No such uniform formula is claimed here.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_global_hermite_pade_staircase.py
```

