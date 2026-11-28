# T4 six-term eta: Kato weight-three all-place height audit

## 0. Corrected verdict

There is a height formalism of exactly the right weight for

```text
0 -> V=H^1(E)(2) -> M_eta -> Q(0) -> 0,       wt(V)=-3.       (0.1)
```

Kato's height is `h_(0,3)`.  His paper even lists (0.1) as the basic
weight-three example: at an archimedean place it is expressed by the `K2`
regulator and at a finite place by the tame/monodromy symbol.  Thus the
statement that *no* weight-`-3` all-place height exists is too strong.

The useful conclusions are nevertheless strictly weaker than the terminal
needed here.

1. For the admissible Hodge variation over the `t`-curve, Kato's geometric
   local height at `I_21` is unconditionally defined and positive when the
   primitive monodromy component is nonzero.
2. Over a number field, the archimedean local height is unconditional.  The
   finite-place definition in Kato's full formalism assumes weight-monodromy
   and the conjectural rationality, `ell`-independence and positivity of the
   primitive monodromy norm.  Kato states that these conditions are known in
   many cases, not as a theorem covering every mixed motive used here.
3. Even granting all those comparisons for `M_eta`, the `I_21` term depends
   only on the Kodaira index `21` and the winding `7`.  Both are locally
   constant in `(A,b)`.  Its coefficient Hessian is therefore the zero
   `2 x 2` matrix.
4. Kato positivity is positivity of a scalar monodromy norm.  It is not a
   curvature theorem asserting that the Hessian of the scalar height in two
   coefficient directions is positive definite.
5. BGGP's second framed height and syntomic regulators do not fill this gap:
   the former has no all-place positivity/degeneration theorem and the latter
   gives `p`-adic periods, not an ordered real rank-two form.

Hence retaining the logarithmic singularity is compatible with a genuine
weight-three height theory, but it does not supply the required rank-two
positive terminal.

```text
KATO_GEOMETRIC_H_0_3_AT_I21:               DEFINED_AND_POSITIVE
KATO_ARCHIMEDEAN_H_0_3:                    DEFINED
KATO_FINITE_ALLPLACE_H_0_3_IN_FULL_GENERALITY: CONDITIONAL
I21_MONODROMY_COEFFICIENT_HESSIAN_A_B:      ZERO
BGGP_HT2_ADELIC_POSITIVITY:                 NOT_SUPPLIED
SYNTOMIC_REAL_SPD_RANK2_FORM:               NOT_SUPPLIED
RANK2_ADELIC_HEIGHT_TERMINAL:               OPEN
SCHANUEL_PROVED:                            FALSE
```

## 1. Exact match with Kato's indices

The elliptic polarization gives a perfect alternating pairing

```text
V tensor V -> Q(3),       V ~= V^vee(3).
```

For Kato's indices take `w=0`, `d=3`.  Then

```text
P_(0,3)=(gr^W_0 M_eta)^* tensor gr^W_-3 M_eta = V.    (1.1)
```

This is precisely the polarized pure object required in the definition.  It
does not require an illegal Tate twist to weight `-1`.  The classical
biextension/Lear theorems and Kato's `d=3` height are different theories.

For an admissible variation on a punctured curve, let `N_x` be logarithmic
monodromy, `W'` its relative monodromy filtration, and

```text
N_(x,0,3) in Hom_HS(Q,(gr^W'_-2 P_(0,3))_prim(-1))    (1.2)
```

the primitive component furnished by Deligne's splitting.  Kato defines

```text
h_(0,3,x)(M_eta)
  = <N_(x,0,3),N_(x,0,3)>_(N_x,0)^(1/3) >= 0.         (1.3)
```

The form in (1.3) is the polarized primitive Hodge metric and is positive
definite.  Therefore the local height is zero exactly when (1.2) is zero.
The nonzero winding of `eta` shows that the logarithmic extension is not
nonsingular; identifying its winding generator with (1.2), including the
integral normalization, is the remaining tame-to-primitive comparison.

Kato's 2013 paper, Section 3.7(2), gives exactly the extension (0.1) and says
that `h_(0,3,v)` is expressed by the `K2` regulator at infinity and by the
tame symbol at a finite place.  This is direct evidence that the type is
correct, but it is not a rank-two Hessian theorem.

## 2. The `I_21` monodromy calculation

The standard rational nilpotent model makes the normalization issue visible.
Choose a symplectic basis `(a,b)` of `V` such that the elliptic monodromy is

```text
N_V(a)=0,       N_V(b)=n a,       n=21.                (2.1)
```

If the winding generator is normalized so that the extension component is
`w b`, with `w=7`, the total logarithm on `(e_0,b,a)` is

```text
N(e_0)=w b,       N(b)=n a,       N(a)=0.              (2.2)
```

Thus

```text
N^2(e_0)=n w a=147 a,       N^3=0.                     (2.3)
```

The occurrence of `147` is compatible with the independently proved cup
identity `eta cup {t}=147{x,y,z}`.  It is not by itself a proof that the two
normalizations agree.

With `<a,b>=1`, the primitive monodromy norm represented by (2.2) has the
standard candidate

```text
q_I21=<N_V(wb),wb>=n w^2=21*49=1029,
h_I21=q_I21^(1/3)=7*3^(1/3).                           (2.4)
```

This has the required base-change behavior: the ramified pullback from the
`I_3` model multiplies the whole logarithm by seven, hence multiplies the
cube-root height by seven.  Formula (2.4) should be booked only after proving
that the tame winding basis used in the Gersten audit is the primitive basis
used by Kato's polarization.  In particular it must not be confused with the
two graph diagnostics `7/3` and `14/3` from the earlier audit.

The rank conclusion does not depend on this normalization.  For

```text
c(t)=1-A t-b t^2,
```

the germ at `t=0` always has `c(0)=1`, ramification order seven, Kodaira type
`I_21`, and winding seven.  Consequently every local coefficient of the form

```text
F(n,w),       (n,w)=(21,7),                            (2.5)
```

is constant on the coefficient surface.  Therefore

```text
(partial_i partial_j F(21,7))_(i,j in {A,b})=0.        (2.6)
```

The `I_21` logarithmic term is positive as a scalar but has coefficient rank
zero.  It cannot be the source of the already certified rank-two
Gauss--Manin derivative.

## 3. Geometric height versus arithmetic all-place height

These two applications of Kato's construction must be separated.

### 3.1 Function-field/Hodge variation

For the admissible VMHS over `P^1_t` the existence of the relative monodromy
filtration and the polarized primitive form are Hodge-theoretic theorems.
The geometric height is

```text
h_(0,3)(M_eta)=sum_(x in P1) h_(0,3,x)(M_eta).          (3.1)
```

Only singular points contribute.  The previous Gersten calculation gives
zero rational vertical boundary at the seven `I_1` fibers and at `IV*`
(away from the isolated two-primary issue), while `I_21` has winding
`+/-7`.  Thus (3.1) detects the retained cusp singularity.  It is a number
attached to the variation over the `t`-curve, not a metric Hessian on the
`(A,b)` coefficient plane.

### 3.2 Number-field specializations

For a smooth specialization `t=t_0`, Kato's archimedean term is

```text
h_(0,3,infinity)(M_eta(t_0))
 = ||delta_(0,3)(M_eta(t_0))||_Hdg^(2/3),              (3.2)
```

up to the real/complex-place factor in his convention.  This is the
archimedean `K2` regulator norm.

At a finite place `v`, the proposed logarithmic local height is

```text
h_(0,3,v)=log N(v) *
  <N_(v,0,3),N_(v,0,3)>_(N_v,0)^(1/3).                (3.3)
```

The 2017 formulation explicitly assumes:

```text
(K1) weight-monodromy for every pure graded quotient;
(K2) rationality and ell-independence of the norm in (3.3);
(K3) nonnegativity, and vanishing only for zero primitive component.
```

For the semistable elliptic graded piece, `(K1)` is available.  The explicit
tame symbols strongly constrain `(K2)`.  A proof for the same integral mixed
extension at every arithmetic prime, especially `2,3,7`, has not been
supplied here; nor has `(K3)` been proved by constructing the required pure
primitive motive over every residue field.  Calling (3.3) an unconditional
all-place height for this exact integral owner would therefore overstate the
literature.

Kato also records asymptotic specialization formulae of the form

```text
h_(0,3,v)(M(t))
 = h_(0,3,0)(M) * (-log|t|_v) + O(1).                 (3.4)
```

They explain the role of the cusp coefficient.  The paper says these were
proved in many cases; it does not provide a universal theorem giving the
uniform two-parameter Hessian and bad-prime integral comparison needed here.

## 4. Why the other theories do not add rank two

### 4.1 Bloch--Beilinson and Gillet--Soule

Their classical height pairing is a pairing between complementary
homologically trivial cycles, or equivalently between dual extension
classes.  It is the `d=1` portion of Kato's ledger, not a positivity theorem
for (0.1).  The nonzero higher regulator of `eta` also prevents silently
placing it in a zero-regulator higher arithmetic Chow pairing.

### 4.2 Lear extensions and height jumps

The effective height-jump theorems for normal functions use a polarized
variation of weight `-1` (often specifically of type
`(-1,0)+(0,-1)`).  They do not apply to `V` of weight `-3`.  Moreover a
single boundary parameter has zero strict jump by degree-one homogeneity.
Kato's nonzero coefficient (1.3) is a divisorial logarithmic slope, not a
contradiction to the zero strict jump.

### 4.3 BGGP framed heights

For `X=E` and `p=q=n=2`, BGGP's first height is zero.  The second height is a
real archimedean invariant of a framed MHS, but the paper proves neither
positive definiteness nor an adelic extension nor a Lear/Kato comparison at
the `I_21` degeneration.  It cannot presently replace (3.2)--(3.3).

### 4.4 Syntomic and p-adic heights

Nekovar--Niziol syntomic cohomology supplies semistable regulator classes and
period comparisons; finite-polynomial and Vologodsky methods can make local
periods explicit.  They do not canonically turn the two coefficient labels
into an ordered real SPD form.  A `Q_p`-valued nonzero determinant is not a
real least-eigenvalue estimate, and standard p-adic heights also depend on a
global logarithm and Hodge splittings unless extra ordinary/Panchishkin data
are proved.

## 5. The minimal new theorem

The exact missing input is now narrower than “construct a weight-three
height.”  One needs a **Kato--Lear adelic curvature theorem** for this higher
normal function.  In a usable form it would assert the existence of an
adelically metrized line `L_eta` on the `(A,b)` coefficient surface such
that:

1. its logarithmic extension along the `I_21` divisor has coefficient
   `h_(0,3,0)(M_eta)` from (1.3), with an explicit tame-to-primitive
   normalization;
2. its archimedean curvature satisfies, for coefficient tangent vectors,

   ```text
   Theta(L_eta)(partial_i,conj(partial_j))
      = <delta_i(eta),delta_j(eta)>_Hdg + B_ij,         (5.1)
   ```

   with `B` controlled and the pullback matrix strictly positive on the
   primitive circuit lattice;
3. the boundary slope contributes the zero smooth Hessian in (2.6), while
   the regular interior term in (5.1) is identified with (or bounded below
   by) the already certified integrated Hodge--Deligne rank-two Gram;
4. model metrics at every finite place, including `2,3,7`, satisfy the same
   integral comparison and the product formula;
5. the resulting height is attached to the same `eta`, `TSym^h` and
   Common--Roy owner, with all comparison costs charged.

No cited theorem supplies these five clauses.  Clause 2, rather than mere
nonnegativity of (1.3), is the genuinely new positivity statement.

## 6. Primary sources

- K. Kato, *Heights of mixed motives*, especially Sections 2.1--2.3,
  3.1--3.7 and 5.4--5.5: <https://arxiv.org/abs/1306.5693>.
- K. Kato, *Height functions for motives*, Sections 1.6--1.7; finite-place
  rationality, independence and positivity are explicitly hypotheses:
  <https://arxiv.org/abs/1701.07082>.
- J. I. Burgos Gil, S. Goswami and G. Pearlstein, *Height Pairing on Higher
  Cycles and Mixed Hodge Structures II*: <https://arxiv.org/abs/2410.17167>.
- J. I. Burgos Gil, D. Holmes and R. de Jong, *Positivity of the Height Jump
  Divisor*: <https://arxiv.org/abs/1701.00370>.
- J. Nekovar and W. Niziol, *Syntomic cohomology and regulators for varieties
  over p-adic fields*: <https://arxiv.org/abs/1309.7620>.
- A. Besser, D. Loeffler and S. L. Zerbes, *Finite polynomial cohomology for
  general varieties*: <https://arxiv.org/abs/1405.7527>.

## 7. Reproducibility

Run

```text
python computations/check_t4_sixterm_eta_kato_weight3_allplace_height.py
```

The checker verifies the weight/index match, the normalized three-step
monodromy model, the `147` second iterate, base-change scaling, the candidate
primitive norm and the zero `(A,b)` Hessian of every winding-only cusp term.

