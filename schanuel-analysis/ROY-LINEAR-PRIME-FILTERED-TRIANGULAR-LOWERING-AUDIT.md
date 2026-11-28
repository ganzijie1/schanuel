# Roy linear-prime filtered triangular lowering audit

Date: 2026-11-27

## 1. Verdict

Work with the same selected Roy polynomial `P`, the same primitive linear
prime

```text
Q=beta V-alpha U,       gcd(alpha,beta)=1,
X=uU+vV,                u beta+v alpha=1,
```

and the same endpoint `Phi_(P,Q)` emitted in
`ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md`.  No polynomial or endpoint is
reselected in this note.

The ordinary pure-constant localized SKI cannot be upgraded to the strict
lowering-stable SKI required by the old AFREC criterion, over `Z` or after
any localization.
The obstruction is already the unit two-state chain

```text
e_(m,k,1,A) --L--> e_(m,k,0,A).                            (1.1)
```

Thus the obstruction is not a large Smith factor and cannot be removed by
paying a larger denominator.

There is, however, an exact replacement on the same endpoint.  Retain the
whole pure-constant derivative collar as filtration degree zero.  It is an
integral lowering-stable submodule, the quotient lowering is integral, and
the endpoint induces the literal common positive-coefficient bulk on the
associated graded.  The only off-diagonal tangent-lowering block is an
explicit two-collar map with coefficients `1` and `m beta+alpha`.  Hence the
correct same-object structure is a two-step filtered triangular SKI, not an
invariant rank-one splitting.

After choosing one nonzero pure constant column `e`, the ordinary localized
SKI still gives a triangular source lowering.  Its diagonal common-bulk
operator is integral, and the exact denominator of its off-diagonal row
divides the same pure constant `c_e`.  Therefore its denominator height is
subcritical on the active Roy tuple.  This does not construct the complete
FFR folded homotopy: that homotopy must retain this nonzero extension as a
typed returned face or add cells which kill it.

## 2. The integral two-step filtration

Use live source labels

```text
x=(m,k,n,a),       0<=a<=A,
C_x=X^n D_ZW^k partial_Z^a P((m beta+alpha)X,w_m),
w_m=3*2^m.                                                (2.1)
```

The source tangent lowering is

```text
L e_(m,k,n,a)
 =n e_(m,k,n-1,a)+(m beta+alpha)e_(m,k,n,a+1),            (2.2)
```

with out-of-range labels zero.  Let

```text
C=<e_(m,k,0,A): all retained m,k>_Z,       F_0 S=C,
F_1 S=S.                                                   (2.3)
```

Every column in `C` is a pure constant and `L(C)=0`.  On the target use

```text
F_0 T=Z*1,       F_1 T=Z<1,X,...,X^D>.                    (2.4)
```

Ordinary differentiation kills `F_0 T`, so `Phi` is a morphism of these
two-step filtered lowering modules.  Write source and target matrices in
filtration order.  Then

```text
L=[0  delta_C; 0 A_bar],       d/dX=[0 d_1; 0 D_bar],
Phi=[v c_R; 0 B_bar].                                      (2.5)
```

All blocks in (2.5) are integral.  In particular, passing to associated
graded gives the exact same-object intertwiner

```text
D_bar B_bar=B_bar A_bar.                                  (2.6)
```

No source localization is required for (2.5)--(2.6).

The off-diagonal block has precisely the following support:

```text
delta_C e_(m,k,1,A)=e_(m,k,0,A),
delta_C e_(m,k,0,A-1)=(m beta+alpha)e_(m,k,0,A),           (2.7)
```

and is zero on every other label.  Thus its support has at most two source
columns for each `(m,k)` and

```text
max |delta_C| <= max(1,max_m |m beta+alpha|).              (2.8)
```

The jet shift preserves `C` (apart from its already declared upper-jet
face) and preserves the coordinate complement.  It commutes with (2.2).
Consequently this filtration simultaneously retains the tangent lowering,
the ordinary jet shift and the same based relation resolution.  It is not a
claim that the four production faces have already been folded.

## 3. Minimal strict-splitting obstruction

Assume that `H>=1`.  For every basis vector

```text
e_i=e_(m,k,0,A) in C
```

there is a basis vector `x_i=e_(m,k,1,A)` satisfying

```text
Lx_i=e_i,       Le_i=0.                                   (3.1)
```

Hence `C` is contained in `im L`.  Let `R` be any localization of `Z` and
let `0!=e_* in C_R` generate a direct summand.  If

```text
S_R=R e_* direct_sum K,       L(K) subset K,              (3.2)
```

then choose `x_*` with `Lx_*=e_*` using (3.1).  Writing
`x_*=r e_*+k` gives `e_*=Lk in K`, contradicting (3.2).  Therefore:

```text
no nonzero returned line in C has an L-invariant complement,
over any localization.                                    (3.3)
```

The same obstruction appears as a nonsplit extension class.  In the
quotient `S/C`, every `[x_i]` lies in `ker A_bar`, while

```text
delta_C([x_i])=e_i.                                       (3.4)
```

A change of filtered splitting by `h:S/C->C` changes the leakage by
`delta_C+h A_bar` because `L|C=0`.  Formula (3.4) is unchanged.  Thus no
degree-zero triangular shear can remove the extension.  The obstruction is
primitive: its displayed coefficient is exactly one.

There is a stronger, choice-free formulation which rules out the old AFREC
stable-lift condition, not merely this coordinate complement.  Put

```text
K=ker B,       K_0=ker Phi.                                (3.5)
```

The rank jump makes `K/K_0` a torsion-free rank-one returned module.  For a
pure constant `e=e_(m,k,0,A)` with value `c_e!=0`, put
`x=e_(m,k,1,A)`.  On the same endpoint,

```text
Phi(e)=c_e,       Phi(x)=c_e X,       Lx=e.                (3.6)
```

Thus `e in K\K_0`.  The class `q=x+K` in `S/K` is killed by the induced
lowering, but its connecting class is

```text
partial(q)=[e] != 0 in K/K_0.                              (3.7)
```

If a lowering-equivariant lift `sigma:S/K->S/K_0` existed, then
`L sigma(q)=sigma(Lq)=0`.  Every lift has the form `x+k` with `k in K`, and
intertwining gives `Lk in K_0`; hence

```text
[L(x+k)]=[e] !=0 in K/K_0,                                 (3.8)
```

a contradiction.  This is exactly the failure of the `G`-stable lift in the
old lowering-stable SKI criterion.  It is independent of the chosen generator
of `K/K_0`, and its nonzero class survives every localization of `Z`.

This refutes every strict tangent-lowering-stable SKI lift on this endpoint,
including one obtained by mixing other kernel directions.  It does not refute
a larger typed mapping-cone or FFR construction which retains (2.7) as a face
and adds an appropriate companion cell.

## 4. Localized triangular SKI and exact denominator

Choose one pure constant source basis vector `e` whose endpoint value
`c_e` is nonzero.  As in
`ROY-LINEAR-PRIME-RETURN-FACTOR-BOUND.md`, one can take `k=0` and some
`m<=J`, with

```text
c_e=A! Q_A(3*2^m),       c_e!=0.                          (4.1)
```

Over `R=Z[1/c_e]`, put

```text
f_j=e_j-(c(e_j)/c_e)e       (j!=e).                       (4.2)
```

In the basis `(e,(f_j))`, the endpoint and tangent lowering have the exact
forms

```text
Phi'=[c_e 0; 0 B],       L'=[0 delta_e; 0 A_e].            (4.3)
```

Here `A_e` is literally the integer submatrix obtained from `L` by deleting
the row and column of `e`.  This integrality is stronger than the general
rational projector statement and follows from `Le=0`.  If `d_1` is the
target row which extracts the coefficient of `X`, intertwining gives

```text
c_e delta_e=d_1 B,       D_bar B=B A_e.                   (4.4)
```

Therefore the exact denominator of the triangular leakage is

```text
D_tri=lcm_(j!=e) |c_e|/gcd(|c_e|,(d_1B)_j),
D_tri divides |c_e|.                                      (4.5)
```

On the active Roy tuple,

```text
log D_tri <= log|c_e|
 <= A log(max(2,A))+log H(P)+O(J^2+J)
 =O(N^(6/5+o(1)))=o(N^(27/20)).                           (4.6)
```

Repeated powers of the diagonal common-bulk operator do not multiply this
denominator: `A_e` is integral.  A calculation which repeatedly reprojects
with the rank-one projector and charges `c_e` at every lowering level is
therefore an artefact.  The extension row is paid once in the triangular
presentation.

Formula (4.6) controls the denominator.  It does not by itself bound every
numerator in the full returned chart, nor does it supply the weighted T2
metric.

## 5. Replacement interface for the folded proof

The old strict requirement

```text
lowering-stable rank-one SKI complement
```

must be replaced, for this endpoint, by the following typed interface:

```text
FTS-1  retain the integral pure-constant collar C;
FTS-2  use the filtered matrices (2.5) and associated-graded bulk (2.6);
FTS-3  retain the two explicit returned arrows (2.7), rather than deleting
       them by a nonexistent invariant splitting;
FTS-4  totalize those arrows with the actual R/S/C Spencer companions and
       the upper/lower production faces;
FTS-5  construct an evaluation-compatible contraction of that enlarged
       typed complex and bound its numerator/metric height.
```

`FTS-1`--`FTS-3` are proved here with denominator one.  The optional
rank-one triangular chart has the one-time denominator (4.5), which is
subcritical.  `FTS-4`--`FTS-5` remain open.  In particular this audit does
not close FFR, FREA, Gate I, or Schanuel.

## 6. Status

```text
same selected P and same saturated endpoint                     YES
integral two-step lowering filtration                            PROVED
associated-graded common positive-coefficient bulk               PROVED
exact two-collar leakage support                                  PROVED
old AFREC tangent-lowering-stable SKI lift                         IMPOSSIBLE
intrinsic connecting class [e] in K/K_0                            NONZERO
obstruction survives every localization                          PROVED
localized triangular diagonal bulk integral                      PROVED
D_tri divides the same pure constant c_e                          PROVED
log D_tri=o(N^u)                                                  PROVED
typed totalization with all folded faces                          OPEN
evaluation-compatible folded contraction and weighted metric      OPEN
Gate I                                                            OPEN
Schanuel                                                   NOT CLAIMED
```

## 7. Checker

Run

```text
python computations/check_roy_linear_prime_filtered_triangular_lowering.py
```

The checker constructs the same coefficient-bearing endpoint, verifies the
filtered blocks and exact support (2.7), proves the associated-graded
intertwiner, exhibits every unit obstruction chain, performs the localized
source shear, and verifies (4.3)--(4.5) with exact rational arithmetic.
