# Actual relative-DROC mod-three obstruction audit

Date: 2026-11-28

## 1. Verdict

The owner-three congruence in relative DROC has a canonical obstruction
class.  Let

```text
M:S -> T,                 Mz=3E,
lambda in T^*,            lambda(E)=1,
h in T^*,                 h(E)=1,
q=h-lambda.                                      (1.1)
```

Then `q(E)=0`, and the rank-one target shear `P=I+Eq` admits the
certificate-fixing integral source shear

```text
S_rel=I+z(qM/3)                                  (1.2)
```

if and only if

```text
omega_3(q):=[qM]=0 in Hom(S,Z)/3 Hom(S,Z).       (1.3)
```

Thus the actual same-object Roy attachment problem is an affine linear
lifting problem modulo three.  If `W` is the lattice of rows supplied by a
typed Roy packet or comparison map, an acceptable row is exactly

```text
h in W,
h(E)=1,
hM=lambda M (mod 3).                              (1.4)
```

This separates two independent requirements that earlier finite examples
can otherwise blur: owner normalization over `Z`, and congruence on the
whole actual source modulo three.

For a source extension `M^+=[M A]`, vanishing on the old source does not
propagate formally.  One has the exact collar rule

```text
omega_3^+(q)=0
iff omega_3(q)=0 and qA=0 (mod 3).                (1.5)
```

Consequently a fixed global relation resolution, primitive lowest-jet owner
and literal relation prefixes do not by themselves prove the all-window
relative-DROC congruence.  The production attachment must kill the new
columns in (1.5), or provide a compatible correction of `h`.

The two existing actual finite candidates both pass (1.3) through windows
`0,...,4`.  The literal six-total-row candidate stabilizes after window one,
but is not a typed Roy row.  The repaired direct-B3 candidate is typed on the
current folded scalar orbit and is normalized, but its six-row packet has
rank three and its checked correction height grows as `36*3^q`.  Neither
finite calculation is an arbitrary-window, full-rank same-object Roy
attachment.

```text
RELATIVE-DROC OBSTRUCTION CLASS                         omega_3(q)=[qM]
COLUMN-EXTENSION COLLAR CRITERION                       qA=0 mod 3
OWNER NORMALIZATION AND MOD-3 CONGRUENCE                INDEPENDENT GATES
FIXED GLOBAL RESOLUTION IMPLIES PRODUCTION CONGRUENCE   NO
LITERAL ACTUAL CANDIDATE q=0..4                        PASSES
LITERAL CANDIDATE TYPED AS ROY ROW                     NO
DIRECT B3 REPAIRED CANDIDATE q=0..4                    PASSES
DIRECT B3 FULL-RANK BIVARIATE PROVIDER                 NO
ARBITRARY-WINDOW SAME-OBJECT ROY ATTACHMENT             OPEN
SCHANUEL PROVED                                        FALSE
```

## 2. Exact obstruction theorem

Since `Mz=3E` and `qE=0`, the rational row

```text
t=qM/3                                             (2.1)
```

satisfies `tz=0`.  If `t` is integral, the determinant lemma gives

```text
det(I+Eq)=1,
det(I+zt)=1,                                      (2.2)
```

and direct multiplication gives

```text
(I+Eq)M=M+EqM=M+Mzt=M(I+zt).                     (2.3)
```

Conversely, in the split basis `(z,K)` used by relative DROC, comparison of
the owner coordinate forces the source correction row to be `qM/3`.
Therefore integrality is equivalent to (1.3).  In matrix language, the
reduction of `q` must lie in the left kernel of the reduction of `M` over
`F_3`.  Equivalently, `h mod 3` and `lambda mod 3` induce the same
functional on `im(M mod 3)`.

If the Roy row is transported by an actual based comparison

```text
C:T_actual -> T_Roy,
h=h_R C,                                           (2.4)
```

then the complete arithmetic acceptance test is

```text
h_R C(E)=1,
(h_R C-lambda)M=0 (mod 3).                         (2.5)
```

This is the exact place where the analytic row must meet the fixed global
resolution and production attachment.  Equality of an untyped coefficient
list with a Roy coefficient list is insufficient.

## 3. Prefix and collar theorem

Let the next window add source columns `A` while retaining the old based
map:

```text
M^+=[M A].                                         (3.1)
```

Then

```text
qM^+=[qM qA].                                      (3.2)
```

Reduction modulo three proves (1.5) immediately.  Iterating gives a useful
all-window reduction: after one base window, it is necessary and sufficient
to annihilate every newly attached production collar modulo three.

If the target row also changes with the window, write `q^+=q+delta` on the
retained target.  The exact condition becomes

```text
delta M=0 (mod 3),
(q+delta)A=0 (mod 3),                              (3.3)
```

together with `(q+delta)(E)=0`.  Hence a uniform construction may correct
the row recursively, but each correction must lie in the old mod-three left
kernel and preserve the owner.  This is a finite linear system over `F_3`
at every collar; metric/Roy-small bounds on integral lifts are an additional
problem, not a consequence of solvability over `F_3`.

## 4. Actual finite comparison

For the literal candidate

```text
h=(1,2,-3,0,-2,2),
lambda=e_(0,0,0)^T,                                (4.1)
```

the exact actual endpoints satisfy `omega_3(h-lambda)=0` for every scanned
window.  The correction `t=(h-lambda)M/3` has ledgers

```text
q=0:       (nnz,max,l1)=(24,18,168),
q=1,...,4: (nnz,max,l1)=(40,18,232).               (4.2)
```

The semantically labelled correction is identical for `q=1,...,4`; thus
the checked later collars contribute zero obstruction and zero new support.
This is a strong algebraic pattern, but (4.1) still acts on six literal total
rows not identified with the analytic Roy halo.

For the folded direct-B3 target, use the normalized repaired row

```text
h_*=(1,2,-3,0,-2,1),
q_*=h_*-e_(0,0).                                    (4.3)
```

Its transported owner is

```text
E_B3=(1,0,0,-14,-28,-56)^T,                        (4.4)
```

so `h_*(E_B3)=1`, `q_*(E_B3)=0`, and the mod-three obstruction vanishes in
all five scanned windows.  The exact finite ledger obeys

```text
nnz(t_q)=12(q+1),
max|t_q|=36*3^q,
||t_q||_1=240*3^q-80,                q=0,...,4.     (4.5)
```

Old labelled entries are retained, so the congruence is collar-compatible
in the scan.  But (4.5) shows why congruence is only the integral gate: this
particular folded attachment does not supply a uniform small correction,
and its raw six rows have rank three rather than the needed full bivariate
rank.

## 5. Precise remaining construction target

A successful actual same-object theorem must emit a based comparison `C_q`
and Roy row `h_R,q` satisfying, uniformly in the relation prime and window,

```text
1. h_R,q C_q(E_q)=1;
2. (h_R,q C_q-lambda_q)M_q=0 mod 3;
3. every new production collar satisfies the compatible form of (3.3);
4. integral lifts have the required subcritical Roy/height bound;
5. the attached Roy packet has the required analytic rank and raw-row type.
```

The fixed global resolution supplies the relation-side prefix and primitive
owner needed to state these conditions canonically.  It does not supply
items 2--5 on production columns.  This is the exact remaining boundary,
not an unresolved ambiguity about the factor three.

## 6. Exact checker

Run

```powershell
python computations/check_t4_actual_relative_droc_mod3_obstruction.py
```

The checker verifies the column-extension theorem on sharp positive and
negative collars, then scans the two actual finite candidates without
materializing their square rank-one shear matrices.  It checks owner
normalization, mod-three obstruction vanishing, certificate fixing, semantic
prefix behavior and the exact finite height formulas above.
