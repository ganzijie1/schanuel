# T4 Roy controlled integral graph normal form audit

Date: 2026-11-28

## 0. Verdict

Let `A,B in Z^(r x 2r)` have rank `r`, and suppose

```text
M=[A;B] in Z^(2r x 2r),       det M != 0.             (0.1)
```

The integral graph normal form is not an existence problem.  The lattice

```text
K_B=ker_Z B                                             (0.2)
```

is primitive, hence every integral basis `K` of `K_B` has a unimodular
completion `U=[K,C]`.  Consequently

```text
[A;B]U=[AK AC; 0 BC]=[A_0 A_1;0 B_1],                (0.3)
```

with no localization and no denominator.  Moreover the diagonal
determinants are intrinsic:

```text
|det B_1|=Delta_r(B),
|det A_0|=Delta_(2r)(M)/Delta_r(B),
|det M|/Delta_r(A)
 =|det A_0| Delta_r(B)/Delta_r(A).                    (0.4)
```

Thus Smith/Hermite theory proves exact integral existence but does not prove
the desired subcritical inequality.  It cannot move a large factor out of
`det A_0`, and the height of its unimodular multipliers is not controlled by
the Smith factors.  A Fibonacci rank-one family has unit Smith data while
every completion of the primitive kernel generator has height comparable to
the input coefficients.

For a determinant-line consumer, the completion can be avoided.  The
primitive exterior contraction

```text
kappa_B=i_(wedge^r B) Omega / Delta_r(B)              (0.5)
```

generates `det K_B`, and

```text
(wedge^r A)(kappa_B)
 = +/- det[A;B]/Delta_r(B)=+/-det A_0.                (0.6)
```

This removes the height of `C` and `U`, but not the intrinsic relative
determinant in (0.6).  Bombieri--Vaaler controls a product of norms of kernel
vectors; by Hadamard it still pays `r log ||A||` plus the primitive-kernel
covolume, so the presently available marginal height envelope remains
supercritical.

The proposed consecutive derivative orbit is substantially more structured.
Let

```text
X=(P,DP,...,D^(2r-1)P),
L=ord(P),       T=L-2r+1,       c=(D^L P)(0,1).       (0.7)
```

If `B` consists of the lowest `r` consecutive origin-tail jets
`T,...,T+r-1` and `A` of the next `r` jets, then in the displayed derivative
order

```text
B=[0 B_1],       [A;B]=[A_0 A_1;0 B_1],             (0.8)
```

already with `U=I` (or a norm-one reversal permutation).  Both `A_0` and
`B_1` are reverse triangular with anti-diagonal `c`, hence

```text
|det A_0|=|det B_1|=|c|^r,
|det[A;B]|=|c|^(2r).                                 (0.9)
```

So the tail flag completely solves integral completion and its height for
this exact row split.  It does **not** solve the determinant inequality:
the new arithmetic target is control or cancellation of `r log|c|` in each
diagonal block.  The conclusion is conditional on the actual selected
`R_I,L_I` being these two consecutive tail halves; an arbitrary labelled
selection does not inherit (0.8).

```text
INTEGRAL_GRAPH_NORMAL_FORM_EXISTS_WITHOUT_DENOMINATORS: PROVED
GRAPH_DIAGONAL_DETERMINANTS_ARE_INTRINSIC:              PROVED
GRAPH_COMPLETION_HEIGHT_CONTROLLED_BY_SMITH_FACTORS:      FALSE
EXTERIOR_CONTRACTION_BYPASSES_COMPLETION_HEIGHT:           PROVED
BOMBIERI_VAALER_ALONE_IS_SUBCRITICAL:                      FALSE
DERIVATIVE_ORBIT_LOWEST_TAIL_GRAPH_FORM:                   PROVED_CONDITIONALLY
DERIVATIVE_ORBIT_INTEGRAL_U_HEIGHT:                        1
DERIVATIVE_ORBIT_DIAGONAL_CONTENT_COST:                    r log|c| PER BLOCK
GRAPH_FORM_ALONE_IMPLIES_SUBCRITICAL_BOUND:                FALSE
ACTUAL_LABELLED_TAIL_HALF_IDENTIFICATION:                  OPEN
ACTUAL_ORBIT_LEADING_CONTENT_BOUND_OR_CANCELLATION:        OPEN
SAME_OBJECT_CONDITIONAL_SCHUR_SUBCRITICAL_BOUND:           OPEN
SCHANUEL_PROVED:                                           FALSE
```

## 1. Integral existence and exact diagonal invariants

Because `B:Z^(2r)->Z^r` has torsion-free image,

```text
Z^(2r)/ker_Z B isomorphic to im(B)                       (1.1)
```

is free.  Therefore `K_B` is a primitive direct summand.  Choose a lattice
basis `K` and complete it to a basis `U=[K,C]` of `Z^(2r)`.  This proves
(0.3) with `U in GL_(2r)(Z)`.

The columns of `C` form a basis of `Z^(2r)/K_B`.  Under the induced
isomorphism with `im(B)`, their images `BC` form a basis of `im(B)`.  Hence

```text
|det(BC)|=[Z^r:im(B)]=Delta_r(B).                    (1.2)
```

Taking determinants in (0.3), using `|det U|=1`, proves every identity in
(0.4).  In particular neither a different kernel basis nor a different
completion can reduce `|det A_0|`.

Smith normal form gives one construction: source and target unimodular
multipliers put `B` into `[0,D_B]`, after a column permutation.  Column
Hermite form gives another.  These algorithms separate exact divisibility
from height: the diagonal invariant factors determine (1.2), but do not
bound the entries of the source multipliers.

## 2. Completion height has no invariant-factor bound

Let `F_n` be the Fibonacci numbers and set

```text
k=(F_n,F_(n+1))^T,
B=(F_(n+1),-F_n).                                    (2.1)
```

Then `Delta_1(B)=1`, `Bk=0`, and `k` is the unique primitive kernel
generator up to sign.  A completion column `c=(x,y)^T` must satisfy

```text
F_n y-F_(n+1)x=+/-1.                                 (2.2)
```

Cassini's identity supplies a solution, and all solutions differ by an
integer multiple of `k`.  Inspecting this one-parameter family gives

```text
min_(|F_n y-F_(n+1)x|=1) max(|x|,|y|)=F_(n-1).       (2.3)
```

Thus unit Smith data can coexist with exponentially growing completion
entries.  Effective Smith/Hermite algorithms still have polynomial bit
complexity; that computational fact is different from the subcritical
analytic height needed by the Roy frame.

Bombieri--Vaaler gives a short **product** of `r` independent kernel-vector
norms in terms of the primitive kernel covolume (equivalently the Euclidean
row covolume divided by `Delta_r(B)`).  Hadamard then only gives the generic
shape

```text
log|det(AK)|
 <= r log||A|| + log covol(K_B) + O(r log r).         (2.4)
```

Under the current marginal entry envelope the first term is not
subcritical.  Nor does this theorem bound a complement `C`.

## 3. Exterior contraction is the correct determinant-line tool

Fix the oriented volume form `Omega` of `Z^(2r)`.  Contracting it by the
row exterior vector `wedge^r B` gives an integral `r`-vector in
`wedge^r K_B`.  Its coordinate content is exactly `Delta_r(B)`, so (0.5)
is primitive.  Evaluation by `wedge^r A` is Laplace expansion of the stacked
determinant and proves (0.6).

Therefore the consumer split is exact:

1. A determinant-line proof should use `kappa_B`; it never needs to build
   the potentially tall complement `C`.
2. A vectorwise proof that needs `2r` individually Roy-small transformed
   columns still needs a bound on `U` (and normally on `U^(-1)`).
3. Both consumers still need a bound on the intrinsic scalar (0.6).

No denominator is hidden in this bypass: division by `Delta_r(B)` is exact
content removal inside the exterior lattice.

## 4. Sharp diagonal-versus-shear countermodel

Take

```text
B=[0,I_r].                                            (4.1)
```

There are two families, both already in graph form with `U=I`:

```text
A_shear=[I_r,H I_r],       det[A_shear;B]=1,
A_diag =[H I_r,I_r],       det[A_diag ;B]=H^r.        (4.2)
```

In both families `Delta_r(A)=Delta_r(B)=1`.  Thus even primitive marginals
and completion height one do not control the normalized mixed determinant.
They only reveal whether the large parameter lies in the disposable shear
`A_1` or the intrinsic diagonal `A_0`.

For the Euclidean source metric, conditioning `B` on `A` gives

```text
C_shear=(1+H^2)^(-1) I_r,
C_diag =H^2(1+H^2)^(-1) I_r.                         (4.3)
```

This is the canonical-correlation interpretation of graph cancellation.
The large off-diagonal shear makes the conditional Gram small and cancels
the large marginal Gram exactly.  Moving the same size to `A_0` removes
that cancellation.

More generally, in Euclidean graph coordinates,

```text
det C=det(A_0)^2 det(B_1)^2/det(AA^T).               (4.4)
```

For a transported metric one must transport the full source Gram; a
unimodular `U` is not generally a Euclidean isometry.  The coordinate-free
Schur determinant identity remains valid.

## 5. Consecutive derivative orbit and the tail flag

Write

```text
a_s=(D^sP)(0,1),       a_s=0 for s<L,       a_L=c.   (5.1)
```

The entry in jet row `k` and orbit column `D^jP` is `a_(k+j)`.  For a low
tail row `k=T+i`, `0<=i<r`, and a low derivative `0<=j<r`,

```text
k+j <= T+2r-2=L-1,                                  (5.2)
```

so the entire lower-left block is zero.  In `B_1`, equality `k+j=L`
occurs on one anti-diagonal and all entries below it vanish.  The same
calculation for the high tail rows and low derivative columns gives the
anti-triangular block `A_0`.  This proves (0.8)--(0.9).

For the literal integral derivation

```text
D=partial_Z+W partial_W,
D(Z^iW^j)=i Z^(i-1)W^j+j Z^iW^j,                    (5.3)
```

the orbit remains integral and

```text
||D^sP||_1 <=(A+B)^s ||P||_1.                        (5.4)
```

Thus producing the `2r` columns costs at most
`(2r-1)log(A+B)`, which is subcritical at the active scale.  This controls
the orbit propagation, not the leading jet `c`: `c` is a prescribed graded
content value at the much deeper order `L`.  A short seed does not by itself
make `c` a unit.

The structure also depends on row ownership.  If the actual `R_I,L_I` are
not precisely the high and low consecutive tail halves (up to bounded
integral row operations), the zero block in (5.2) need not survive.  The
next useful theorem must therefore prove both:

```text
actual labelled tail-half identification,
r log|c| cancellation/control after Delta_r(A) normalization. (5.5)
```

## 6. Exact subcritical target

Graph form reduces the desired logarithmic cost to

```text
log|det A_0|+log Delta_r(B)-log Delta_r(A).           (6.1)
```

A sufficient non-tautological condition is that both diagonal blocks have
operator log height `o(N^u/r)` with `u=27/20`; polynomial entry height is
more than enough because `r=N^(3/5+o(1))` gives `O(r log N)`.  The general
Roy marginal envelope does not imply this condition.

For the derivative-tail chart, (6.1) becomes

```text
2r log|c|-log Delta_r(A)                             (6.2)
```

when `Delta_r(B)=|c|^r`.  Hence the chart is valuable: it replaces an
uncontrolled matrix-completion problem by one scalar content-cancellation
problem.  But (6.2), not the existence of `U`, is now the missing
inequality.

## 7. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_roy_controlled_integral_graph_normal_form.py
```

The checker verifies a nontrivial unimodular graph chart, the exact
determinantal-divisor identities, primitive kernel Plucker content, the two
sharp canonical-correlation branches, the Fibonacci completion lower bound,
and the consecutive derivative-orbit tail factorization for several ranks.
