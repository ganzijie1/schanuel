# Codimensional marked incidence: exact Smith criterion

Date: 2026-11-28

## 0. Verdict

Let `E=Z^D`, let `J=J_T:E->Z^T` be the longitudinal jet matrix, and put

```text
L=ker_Z J,
B=ell_<R|L:L->Z^R,
I=B(L),
L_R=ker B=L intersect ker ell_0 intersect ... intersect ker ell_(R-1).
```

There are three different incidence questions and they must not be merged.

1. Does a good marked residue solve `[J;ell_<R]g=0 mod 16`?
2. Is that residue the reduction of an exact element of `L_R`?
3. Does the Roy-small body hit such an exact good residue?

The first question has an explicit uniform positive answer in every box
containing bidegree `(3,18)`.  With `P_dag` the filtered marked seed, set

```text
H_16(W)=(W^8-1)^2,
G=P_dag H_16.                                       (0.1)
```

The six-column orbit of `G` has Smith type `(1,1,1,1,1,2)`, its old packet
is 2-saturated, and its specified half-column is detected by coefficient of
`W` modulo two.  Moreover every longitudinal jet and every transverse jet
`ell_a(G)` is divisible by 16.  Hence `G` gives a good class in the modular
augmented kernel for arbitrary `T,R`.

The second question is exactly an integral-image/Bockstein condition and is
not automatic.  Fixed finite models exhibit both answers.  The third
question remains a separate Archimedean incidence problem even when the
second is solved.

```text
GOOD_CLASS_MODULAR_INCIDENCE_IN_AUGMENTED_KERNEL: PROVED
EXACT_LR_REDUCTION_INCIDENCE:                    BOCKSTEIN_DEPENDENT
SPLIT_EXACT_SEQUENCE_CRITERION:                  PROVED
AFFINE_SMITH_INCIDENCE_CRITERION:                PROVED
SMALL_EXACT_GOOD_CLASSES_INSIDE_LR:              PROVED
FIXED_HURWITZ_CLASS_UNIFORMLY_LIFTS:             FALSE
GOOD_CLASS_INCIDENCE_EQUALS_ROY_SMALL_HITTING:    FALSE
ACTIVE_UNIFORM_AUGMENTED_BOCKSTEIN_VANISHING:     OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. One finite matrix

Use the monomial basis `Z^iW^j`, `0<=i<=A`, `0<=j<=B`.  Define

```text
J[h;(i,j)]=(h)_i j^(h-i),
N[a;(i,j)]=(a)_i j^(a-i+1),
C_(T,R)=[J_0;...;J_(T-1);N_0;...;N_(R-1)].         (1.1)
```

Thus `ker_Z C_(T,R)=L_R`.  The same coefficient vector defines the orbit
matrix

```text
M(P)=(P,DP,D^2P,S_1P,S_1DP,S_1D^2P),
S_1P(Z,W)=P(Z+1,2W).                                (1.2)
```

The good set `G_16^mark` consists of coefficient residues for which (1.2)
has rank six, its old three columns are 2-saturated, and the specified even
new column has an integral half detected by the fixed terminal character.
This is a nonlinear determinantal subset of `E/16E`, not a submodule.

All conditions in this audit are therefore attached to the same finite
coefficient vector: (1.1) supplies the exact kernel and (1.2) supplies the
mark.

## 2. Modular good-class incidence is solved

Along the exponential curve,

```text
H_16(e^z)=(e^(8z)-1)^2,
D^h H_16(e^z)|_0 in 16Z for every h.
```

For the transverse rows, use `E=W partial_W`.  Directly,

```text
E H_16=16(W^16-W^8),                                (2.1)
```

so every derivative of `EH_16(e^z)` is also divisible by 16.  Leibniz gives

```text
J_h(G)=0 mod 16,   ell_a(G)=0 mod 16                (2.2)
```

for all `h,a`.  At the shifted node,

```text
H_16(2W)=1 mod 16,
```

and differentiation preserves coefficientwise congruence.  Consequently
the marked orbit is the already checked `(1,1,1,1,1,2)` orbit with the same
half-column character.  This proves

```text
G_16^mark intersect ker(C_(T,R) mod 16) != empty    (2.3)
```

uniformly once `A>=3,B>=18`.  The active box has
`A=N^(6/5+o(1)), B=N^(3/5+o(1))`, so capacity is not the issue.

Equation (2.3) is only modular incidence.  It does not say the class belongs
to `L_R/16L_R`.

## 3. Necessary and sufficient exact-lift criteria

### 3.1 Full augmented Smith criterion

Let `g` be an integral representative of a residue satisfying
`C_(T,R)g=0 mod 16` and put

```text
y=C_(T,R)g/16.                                     (3.1)
```

There exists `P=g+16z in L_R` if and only if

```text
y in im_Z C_(T,R).                                  (3.2)
```

Indeed `C(g+16z)=0` is precisely `Cz=-y`.  If
`U C V=diag(s_1,...,s_r,0)` is Smith form, (3.2) is equivalent to

```text
(Uy)_i divisible by s_i for i<=r,
(Uy)_i=0 for i>r.                                   (3.3)
```

Equivalently, adjoining `y` does not enlarge the integral column lattice of
`C`.  This is the checker implementation, using equality of row-Hermite
lattices after transposition.

### 3.2 Split exact-sequence criterion inside `L`

Because `I=B(L)` is free,

```text
0 -> L_R -> L -> I -> 0                             (3.4)
```

splits as abelian groups.  Reducing (3.4) modulo 16 remains exact, and

```text
image(L_R/16L_R -> L/16L)
 =ker(L/16L -> I/16I).                              (3.5)
```

Thus for an exact longitudinal class `[x] in L/16L`,

```text
[x] comes from L_R/16L_R  iff  B(x) in 16I.         (3.6)
```

This is independent of the chosen exact lift of the coefficient residue:
two lifts differ by `16L`, so their `B`-values differ by `16I`.

### 3.3 Affine family criterion

Let a marked family inside `L/16L` be an affine set

```text
g_0+H,
```

where `H` is a submodule, and let
`pi:L/16L -> I/16I` be induced by `B`.  Then

```text
(g_0+H) intersects image(L_R/16L_R)
 iff -pi(g_0) belongs to pi(H).                     (3.7)
```

This is the exact linear/affine Smith test requested.  It applies to each
affine cylinder contained in the nonlinear good set.  For the whole
`G_16^mark`, incidence holds iff at least one such good cylinder passes
(3.7).  The fixed filtered seed and the full good set must not be identified:
failure of one seed cylinder does not prove failure of every good class.

## 4. Fixed finite certificates

Two exact families show what is and is not proved.

First, for `r>=1`,

```text
Q_r=Z^r P_dag,
(A,B,T,R)=(r+3,2,r+6,r).                            (4.1)
```

Then `J_<T(Q_r)=0` and `ell_<R(Q_r)=0` over the integers.  Its orbit Smith
type is `(1,1,1,1,1,2)`, the old packet is primitive, and the labelled mark
survives.  Hence exact good classes inside `L_R` genuinely exist in small
finite families.

Second, the fixed Hurwitz class (0.1) has the following exact lift behavior:

| `(A,B,T,R)` | reduction of an exact element of `L_R` |
|---|---|
| `(3,18,18,0)` | yes |
| `(3,18,18,2)` | yes |
| `(3,18,19,0)` | no |
| `(3,18,19,2)` | no |
| `(4,22,24,0)` | yes |
| `(4,22,24,2)` | yes |
| `(4,22,25,0)` | no |
| `(4,22,25,2)` | no |

Every line satisfies the modular equations.  The negative lines fail only
at (3.2).  They prove that Hurwitz-null modularity and a valid mark do not
force exact liftability.  They do not close the full `G_16^mark`, because a
different good residue may pass (3.2).

## 5. Active conclusion and separation from Roy smallness

For the active exponents, the explicit class `G` fits the box and proves
modular compatibility for all `T` and for the entire HN truncation
`R=N^(6/5+o(1))/log N`.  What is not known is a uniform theorem that either

```text
beta_16^(T,R)(G)=0,
```

or that some other class in `G_16^mark` has zero augmented Bockstein.  The
finite table forbids extrapolating such vanishing merely from redundancy or
from (2.2).

Even a proof of exact good-class incidence would settle only the finite
place.  Roy-small hitting asks additionally for

```text
image(actual Roy-small packet mod 16)
 intersect G_16^mark intersect image(L_R/16L_R) != empty.             (5.1)
```

No Smith calculation of `C_(T,R)` controls the Archimedean body in (5.1).
The research gates are therefore ordered as follows:

```text
modular good class:                    CLOSED POSITIVELY;
exact good class in active L_R:        OPEN (augmented Bockstein);
Roy-small hit of an exact good class:  OPEN AND STRICTLY LATER.
```

## 6. Reproduction

Run

```powershell
python computations/check_t4_codimensional_marked_incidence.py
```

The checker uses only fixed finite certificates.  It verifies the common
orbit/observation matrices, all modular longitudinal and transverse rows,
the split affine criterion, the exact small filtered family, the mixed
Bockstein table, and the active exponent comparisons.
