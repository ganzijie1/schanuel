# T4 two-level HNF--Christoffel ratio audit

Date: 2026-11-27

## 0. Verdict

The upper half of the projective power-weighted frame problem is now
proved.  It does not require a determinant estimate.  If `q=A+1` and `H_c`
is the lower-triangular column HNF used by the actual return checker, then

```text
H_c=D_c U_c,
(D_c)_(jj)=(H_c)_(jj)>=1,
0<=(U_c)_(ij)<1                 (i>j).
```

The path expansion of the inverse of the unit lower-triangular matrix gives

```text
||U_c^(-1)||_2 <= 2^(q-1),
||H_c^(-1)||_2 <= 2^(q-1).                         (0.1)
```

Consequently, for `B>=2`,

```text
||c^(-(B-1)) H_c^(-1)E_c P_K E_c^t H_c^(-t)c^(-(B-1))||_2
   <= 4^(q-1)(B+1)c^2.                             (0.2)
```

For the active levels `c=3^n`, `n<=L`, its logarithm is
`O(A+log(B+1)+L)=o(N^(27/20))`.  With the already necessary boundary
normalization `beta_B=max(1,B-1)`, the same proof also covers `B=1` (and
then the factor `c^2` in (0.2) can be omitted).  Thus

```text
UNIFORM POWER-WEIGHTED UPPER BOUND:                 PROVED
```

The lower half is not proved.  It is, however, exactly equivalent up to a
factor `q` to one explicit ratio of Gram determinants of a two-node
confluent matrix.  This removes the vague appeal to HNF complementarity and
identifies the precise minor estimate still needed.

```text
TWO-LEVEL HNF-PROJECTOR COERCIVITY:                  OPEN_EXPLICIT_RATIO
TWO-NODE CONFLUENT CHRISTOFFEL RATIO REDUCTION:      EXACT
DIRECT COPRIME TOP-FACTOR BEZOUT:                    CRITICAL_THETA_T
PROJECTIVE_POWER_WEIGHTED_FRAME:                     NOT_CONSTRUCTED
SCHANUEL_PROVED:                                     FALSE
```

## 1. The HNF inverse bound pays no Smith determinant

Put `H=DU`, where `D=diag(h_11,...,h_qq)` and
`U_ij=h_ij/h_ii` for `i>j`.  The lower-triangular HNF convention returned
by the checker gives `0<=h_ij<h_ii`, hence `0<=U_ij<1` and `U_ii=1`.
Writing `U=I+N`,

```text
U^(-1)=I-N+N^2-...+(-N)^(q-1).
```

For `i>j`, every summand contributing to `(N^k)_ij` is indexed by a
strictly increasing path from `j` to `i`.  Since every edge has absolute
value less than one, the absolute inverse entry is at most the number of
all such paths, namely `2^(i-j-1)`.  It follows that both the maximum row
sum and maximum column sum of `U^(-1)` are at most `2^(q-1)`.  Hence (0.1)
follows from

```text
||U^(-1)||_2 <= sqrt(||U^(-1)||_1 ||U^(-1)||_infinity),
||D^(-1)||_2 <= 1.
```

This is the point at which a generic determinant-divisor bound was losing
the budget.  The HNF reduction inequalities, not `det H`, control the
inverse operator norm.

The specialization matrix has disjoint rows and

```text
||E_c||_2^2=1+c^2+...+c^(2B) <= (B+1)c^(2B).
```

Since `0<=P_K<=I`, multiplication by `c^(-2(B-1))` proves (0.2).  In the
active parameter ledger,

```text
q=A+1=N^(6/5+o(1)),
L<=N^(33/50+o(1)),
u=27/20,
```

and therefore

```text
log[4^(q-1)(B+1)3^(2L)]
 =O(N^(6/5+o(1))+N^(33/50+o(1)))=o(N^u).           (1.1)
```

This proves the requested uniform upper estimate for every real Roy level,
not only for the checked finite windows.

## 2. Exact Christoffel matrix for the lower bound

Let

```text
d=(A+1)(B+1),
O=O_(A,B,T),
P=I_d-O^t(OO^t)^(-1)O,
alpha_3=3^(-(B-1)),
alpha_9=9^(-(B-1)).
```

Define the `2d by q` matrix

```text
mathcal A = [ alpha_3 P E_3^t H_3^(-t) ]
            [ alpha_9 P E_9^t H_9^(-t) ].          (2.1)
```

Then the actual two-level Gram is exactly

```text
G_2=mathcal A^t mathcal A.                          (2.2)
```

For any matrix `X` with `q` columns put

```text
Delta_r(X)=sum_(|I|=|J|=r) det(X_(I,J))^2.
```

Cauchy--Binet gives

```text
Delta_r(mathcal A)=e_r(G_2),
Delta_q(mathcal A)/Delta_(q-1)(mathcal A)
  =det(G_2)/e_(q-1)(G_2)
  =1/trace(G_2^(-1)).                               (2.3)
```

If `lambda_min` is the least eigenvalue of `G_2`, then

```text
lambda_min/q
 <= Delta_q(mathcal A)/Delta_(q-1)(mathcal A)
 <= lambda_min.                                    (2.4)
```

As `log q=o(N^u)`, `TwoLevelHNFProjectorCoercivity` is therefore equivalent
to the following single explicit statement:

```text
TwoNodeConfluentChristoffelRatio:
  log(Delta_(q-1)(mathcal A)/Delta_q(mathcal A))=o(N^u).  (2.5)
```

This is not a new assumption hidden behind spectral language: every entry
of (2.1) is an explicit rational function of the factorial confluent matrix
`O`, the two monomial evaluation matrices, and the two actual HNFs.

### 2.1 Exact Hermite--Vandermonde interpretation

The origin row space has a particularly concrete description which should
be used by any proof of (2.5).  For `t=(t_0,...,t_(T-1))`, put

```text
phi_t(X)=sum_(k<T)t_k X^k.
```

Then the `(i,j)` entry of `O^t t` is exactly

```text
sum_(k>=i)t_k(k)_i j^(k-i)=phi_t^(i)(j).            (2.6)
```

Thus `im O^t` is the confluent Hermite--Vandermonde space of all derivative
tables of degree-`<T` polynomials at the integer nodes `0,...,B`.  If
`a_c=H_c^(-t)y`, the evaluation covector `E_c^t a_c` is the exponential
table

```text
(a_(c,i)c^j)_(0<=i<=A,0<=j<=B).
```

Consequently (2.2) is the exact least-squares identity

```text
y^tG_2y
 =sum_(c=3,9)c^(-2(B-1))
   min_(deg phi<T) sum_(i,j)|a_(c,i)c^j-phi^(i)(j)|^2.  (2.7)
```

This identifies the missing theorem as a two-exponential Christoffel lower
bound after the actual HNF normalization.  High confluent divided
differences annihilate the comparison tables in (2.6), and their values on
`c^j` produce the powers of `c-1` seen in the return Smith spectrum.
However, the usual Newton/Hermite coefficient bound is exponential in its
total order `T`; before Smith cancellation it costs `exp(Theta(T))`, not
`exp(o(T))`.  Merely changing from monomials to Newton coordinates therefore
does not prove (2.5).  A successful recurrence must cancel the principal
`(c-1)^T` scale inside the adjacent-exterior ratio, leaving only the known
non-top `O(A log T)` Smith scale.

## 3. Projection-free Gram-determinant form

The ratio can also be written without the projector.  Put

```text
O_2=diag(O,O),
B=[alpha_3 H_3^(-1)E_3, alpha_9 H_9^(-1)E_9].
```

For `J subset {1,...,q}`, let `B_J` select the rows in `J` and set

```text
C_J=[O_2]
    [B_J].                                          (3.1)
```

The Schur-complement identity gives

```text
det(C_J C_J^t)=det(OO^t)^2 det(G_2[J,J]).           (3.2)
```

Consequently the common origin factor cancels and (2.5) is exactly

```text
 det(C_all C_all^t)
 ----------------------------------------------- >= exp(-o(N^u)).       (3.3)
 sum_(|J|=q-1) det(C_J C_J^t)
```

Each determinant in (3.3) is in turn a Cauchy--Binet sum of squares of
explicit maximal minors of the two-node confluent matrix `C_J`.  Thus a
future proof may use fraction-free recurrences, a selected-minor injection,
or a Christoffel-kernel comparison without reconstructing the spectral
problem.

## 4. Shortcuts which (3.3) rules out

The following facts do not prove (3.3):

1. `det H_c` or the largest Smith invariant is large.  These control a
   product of lattice scales, while (3.3) compares adjacent exterior
   energies after the origin quotient.
2. The top conormals for `c=3` and `c=9` are nonproportional.  Linear
   independence has no quantitative angle bound; two primitive integral
   directions can have angle tending exponentially to zero.
3. `det G_2` is nonzero.  Coercivity requires comparing it with
   `e_(q-1)(G_2)`, exactly as in (2.3), not merely proving positivity.
4. The upper estimate (0.2) cannot be multiplied over all `q` eigenvalues:
   that would pay an unnecessary `O(A^2)` exponent.  The adjacent-exterior
   ratio (3.3) is the correct quantity.

The remaining lower problem is therefore sharply localized, but it remains
open.  No Schanuel conclusion follows from the proved upper bound alone.

## 5. Coprime return levels do not by themselves close the ratio

Replacing `(3,9)` by `(3,4)` or `(4,5)` is a legitimate analytic variant.
The principal return factors then involve coprime bases `(2^T,3^T)` or
`(3^T,4^T)`, and finite numerical Grams remain well conditioned.  However,
coprimality alone does not give the subcritical selected-minor injection
needed in (3.3).

Already for the first pair, every Bezout identity

```text
2^T x+3^T y=1
```

has `y!=0` and hence

```text
|x|=|1-3^T y|/2^T >= (3/2)^T-2^(-T).              (5.1)
```

Thus a direct Bezout extension of a codimension-one minor can cost
`T log(3/2)+O(1)`, which is `Theta(T)`, not `o(T)`.  Equivalently, after
clearing the two top denominators, the fact that the resulting integer
cofactors have gcd one only bounds a sum of squares below by one; restoring
the denominators loses `exp(-Theta(T))` unless the top factors are shown to
cancel term by term in both adjacent exterior energies.

The same issue appears in a Laplace selected-minor argument.  Extending a
maximal minor of `C_J` by the missing target row produces a vector of
cofactors.  Smith coprimality proves that some integral combination is
nonzero, but does not bound the effective Bezout coefficients or the angle
of that cofactor vector by `exp(o(T))`.  Therefore a successful coprime-level
proof still needs one of:

1. a fraction-free identity cancelling the complete top factors before any
   Bezout step;
2. a norm-preserving injection of the entire denominator cofactor vector
   into full minors; or
3. a direct Christoffel recurrence proving (3.3).

This rules out the naive arithmetic shortcut but not the coprime-level
variant itself.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_twolevel_hnf_christoffel_ratio.py
```

The checker verifies the HNF convention on exact return matrices, the path
bound, the operator estimate, and both forms of the Christoffel ratio.
