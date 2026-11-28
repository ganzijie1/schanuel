# Linear-prime Weyl--Spencer packets versus simulated multiplicity

Date: 2026-11-27

## 1. Question and verdict

Fix the primitive linear prime

```text
Q=beta V-alpha U,
X=uU+vV,
u beta+v alpha=1,
```

the same selected Roy polynomial `P`, and the primitive unweighted tangent
Leibniz cells from `ROY-LINEAR-PRIME-WEYL-SPENCER-TOTALIZATION-AUDIT.md`.
For every live label `lambda=(n,m,k,a)` write

```text
d_2 z_lambda=r_lambda-s_lambda-c_lambda,
d_1(r_lambda,s_lambda,c_lambda)=(R_lambda,S_lambda,C_lambda),
R_lambda-S_lambda-C_lambda=0.                         (1.1)
```

Can successive multiplier/jet layers in (1.1) be used as the
associated-graded packets in the filtered simulated-multiplicity theorem?

**No, not by themselves.**  There is an exact dichotomy.

* In the based label complex the cells are independent on every filtered
  quotient, every prefix is nonzero, and the cumulative matrix is block
  triangular.  However every diagonal Smith factor is `1`; its cumulative
  determinant is a unit and has valuation zero at every prime.
* In the evaluation-compatible Roy endpoint the complete packet is zero by
  Leibniz.  Its active rank is zero, so it has no nonzero prefix determinant.
* Keeping an individual `R`, `S`, or `C` role can give a nonzero endpoint
  vector, but that role is not a boundary.  It therefore loses the
  evaluation-compatible chain return and cannot be credited with a
  same-`a_N` cumulative identity.

Thus these primitive cells are the required **coherence carrier** for a
future theta packet, not the theta simulated-multiplicity packet itself.
They remove leakage integrally, but supply no positive `G_(p,j)`.

## 2. All-window filtered quotient independence

Let `I` be any finite set of live labels, ordered by any filtration that is
a union of whole three-role blocks.  Put

```text
C_2(I)=direct_sum_(lambda in I) Z z_lambda,
C_1(I)=direct_sum_(lambda in I) Z(r_lambda,s_lambda,c_lambda).
```

For one label use the based change

```text
b_lambda=r_lambda-s_lambda-c_lambda,
q^S_lambda=s_lambda,
q^C_lambda=c_lambda.                                  (2.1)
```

Its matrix in the old role basis is

```text
B=[[ 1,0,0],
   [-1,1,0],
   [-1,0,1]],       det B=1.                           (2.2)
```

Consequently `d_2 z_lambda=b_lambda`.  Taking the direct sum of (2.2)
over any prefix gives

```text
d_2|prefix = [I;0;0]
```

in filtration-adapted integral bases.  Hence:

1. every associated-graded label packet is a distinct saturated summand;
2. every prefix map is injective and has a unit maximal minor;
3. the global cumulative matrix is block triangular with identity diagonal;
4. the Smith determinant ideal of every prefix is `(1)`.

In particular, if `T_j` is taken to be this label return, then

```text
v_p(det T_j)=0,
v_p(det T_prefix)=0                                    (2.3)
```

for every rational prime `p`.  This satisfies formal quotient independence
but gives no simulated-multiplicity gain.

There is a tempting but invalid substitute.  In the original Euclidean role
basis,

```text
d_2^t d_2=3 I.                                         (2.4)
```

Thus a prefix of length `t` has Gram determinant `3^t`.  This is not an
integral determinant-line valuation: the unimodular basis change (2.2)
turns the same differential into the coordinate inclusion.  Counting (2.4)
as `t` units of 3-adic multiplicity would make the answer depend on a chosen
Euclidean presentation and is forbidden by the based Smith ledger.

## 3. Evaluation-compatible endpoint

Let `epsilon_I:C_1(I)->Lambda` send formal roles to the actual polynomials

```text
R=theta(X^n F),
S=X^n theta(F),
C=n X^(n-1)F,
F=D_ZW^k partial_Z^a P((m beta+alpha)X,3*2^m).          (3.1)
```

Leibniz is exactly

```text
epsilon_I d_2=0.                                       (3.2)
```

After the unimodular change (2.1), the endpoint block is therefore

```text
epsilon_I B=[0,S,C].                                   (3.3)
```

The independent label packet `b_lambda` has zero image on every layer.
Every exterior symbol containing its endpoint image vanishes.  Hence the
endpoint interpretation has active rank zero and cannot satisfy the active
prefix-nonvanishing hypothesis of simulated multiplicity.

Equation (3.3) also explains why the two surviving companion columns do not
repair the problem.  They are quotient representatives after cancelling a
unit coherence pair; they are not images of the complete boundary.  An
individual companion generally evaluates nontrivially.  The example

```text
P=Z,  n=1, k=0, a=1, tau=2:
(R,S,C)=(1,0,1)                                       (3.4)
```

has complete endpoint packet zero but nonzero `R` and `C`.  Declaring either
individual role to be an evaluation-zero face contradicts (3.4).

## 4. Prefix nonvanishing and the jet ceiling

There are therefore two different prefix statements:

```text
label prefix:       rank(d_2|I_t)=t, Smith content 1;
endpoint packet:    rank(epsilon d_2|I_t)=0.             (4.1)
```

The first is genuine but arithmetically neutral.  The second is the one
needed for an active Schanuel endpoint and it fails already for the first
cell.

Jet repetition cannot change this conclusion.  For fixed `P`, `m`, and
`a`, all iterates `D_ZW^k partial_Z^a P` lie in the finite-dimensional
coefficient space spanned by the monomials of `P` and their `Z`-derivatives.
More importantly, (3.2) holds separately for every `k`.  Adding jet or
multiplier labels creates more formal contractible summands, not nonzero
images of their complete packets.

Thus the primitive cells solve the earlier saturation problem caused by
the weighted `(k+1)` cells, but they do not by that fact simulate
multiplicity.  A separate theta/Dwork operator must put a nonunit diagonal
map on growing quotient packets; the primitive cells may then transport
that map coherently.

## 5. Same-`a_N` return

Appending the complete packet columns to any endpoint matrix `Phi_N` appends
zero columns by (3.2).  It leaves

```text
im(Phi_N) intersect Q E_N=a_N Z E_N                  (5.1)
```

unchanged.  Filtration-preserving unimodular shears fixing `E_N` likewise
preserve the oriented generator `a_N`.  Hence a same-`a_N` return exists for
the label coherence, but the returned identity is only

```text
0=0.                                                   (5.2)
```

It gives no inequality `v_p(c_(p,N)a_N)>=G_(p,N)` with positive `G_(p,N)`.
Conversely, returning a nonzero individual role would require the still-open
endpoint-compatible face-to-Weyl comparison `WST-3`; the existing cellular
faces cannot do it because their evaluations are nonzero.  Therefore the
same-`a_N` condition is formally preserved but no cumulative arithmetic
gain is returned.

## 6. Precise interface for a successful theta lift

The linear-prime model can support simulated multiplicity only after a new
operator supplies, on each growing quotient, maps `Theta_j` satisfying all
of the following:

```text
SMW-1  Theta_j is nonzero on the evaluation-compatible quotient, not only
       on formal labels;
SMW-2  its determinant block has a proved positive p-adic valuation after
       collision and denominator losses;
SMW-3  every active prefix has nonzero determinant (or positive chain Gram)
       on that same endpoint;
SMW-4  the primitive Leibniz cells intertwine Theta_j with multiplier/jet
       translation, including truncated Weyl curvature and upper faces;
SMW-5  the cumulative block-triangular return fixes the primitive constant
       line and yields one identity on the literal a_N;
SMW-6  terminal Smith and weighted-Gram costs are computed once on that
       returned object.
```

The current primitive cells establish only the integral coherence part of
`SMW-4`.  They do not establish `SMW-1`--`SMW-3` or `SMW-5`.

## 7. Status

```text
formal associated-graded label independence                 PROVED
formal block-triangular cumulative determinant               UNIT
formal all-prefix nonvanishing                               PROVED
positive finite-place gain from label determinant            ZERO
evaluation image of each complete primitive packet           ZERO
active endpoint prefix nonvanishing                           FALSE
same-a return of complete coherence                           TRIVIAL 0=0
same-a positive cumulative valuation                          NOT SUPPLIED
primitive cells usable as theta coherence carriers            YES
primitive cells themselves simulate multiplicity              NO
linear-prime simulated-multiplicity provider                  OPEN
Gate I                                                        OPEN
Schanuel                                                NOT CLAIMED
Masullo 940-page material                    EXCLUDED_FALSE_PROOF
```

## 8. Checker

Run

```text
python computations/check_roy_linear_prime_simulated_multiplicity_packets.py
```

The checker verifies every prefix Smith factor, the unit adapted form, the
presentation-dependent raw Gram, symbolic Leibniz annihilation on a finite
multiplier/jet/collar window, the zero active packet rank, the nonzero-role
evaluation obstruction, and invariance of a sample oriented constant ideal.

