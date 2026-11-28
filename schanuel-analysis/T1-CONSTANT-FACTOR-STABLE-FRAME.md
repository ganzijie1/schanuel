# T1: constant-factor stable frame

## 1. Status

Let

```text
M=B+1,  n=(A+1)M,
V=direct_sum_(j=0)^B Q[U][N]/(N^(A+1)),
J=S+N,  A_U=2^S exp(UN),  v=(1,...,1),
H_(L,K)(U)=[A_U^m J^k v]_(0<=m<L,0<=k<K).
```

The T1 target is

```text
L=2M,  K=A+1:
every coordinate e_(j,r) is H(U)x(U), with deg_U x <= C A.   (T1)
```

This note does **not** prove T1 for arbitrary `A,B`.  It proves a normal-form
lemma and an exact finite-dimensional criterion, extends the exact rational
tests well into the anisotropic range `A>L`, and finds no counterexample.
The strongest uniform statement still supported only by finite evidence is

```text
deg_U x <= floor(A/2).                                (C)
```

The distinction between theorem, exact computation, modular evidence, and
conjecture is maintained below.

## 2. Jet-interpolation reformulation (proved)

Put `eta_j=2^j`.  A column indexed by `(m,k)` is the jet at the `M` points
`(j,eta_j)` of the bivariate monomial `X^k Y^m` along the vector field

```text
D_U = partial_X + U Y partial_Y.
```

More precisely, its `(j,r)` entry is

```text
D_U^r(X^kY^m)|(X,Y)=(j,eta_j)
 = eta_j^m sum_(s=0)^r binom(r,s)(mU)^s
                    (k)_(r-s) j^(k-r+s).              (1)
```

Thus T1 is a structured Birkhoff--Hermite interpolation problem: polynomials
of bidegree at most `(A,2B+1)` must lift the constant-coordinate subspace of
the universal `U`-jet map.  It is not the assertion that this map is onto its
whole polynomial codomain.

Formula (1) follows either from the binomial theorem for the commuting
operators `partial_X` and `U Y partial_Y`, or directly from
`A_U^m J^k` on the `j`-th Jordan block.

## 3. Two-layer spectral Hermite normal form (proved)

For each `i` there are unique polynomials `h_i^0,h_i^1 in Q[Y]`, of degree
less than `2M`, such that for `0<=j<M`

```text
h_i^0(eta_j)=delta_ij,       (h_i^0)'(eta_j)=0,
h_i^1(eta_j)=0,       eta_j (h_i^1)'(eta_j)=delta_ij.  (2)
```

This is ordinary first-order confluent Hermite interpolation at the distinct
rational nodes `eta_j`.  Taylor expansion at `eta_j`, after substituting
`Y=eta_j exp(Z)`, gives

```text
h_i^0(eta_j exp Z) = delta_ij + Z^2 c_ij(Z),
h_i^1(eta_j exp Z) = delta_ij Z + Z^2 d_ij(Z),         (3)
```

where the series may be truncated at any prescribed finite order and have
rational coefficients.  Substitution `Z=UN` in the nilpotent blocks proves

```text
h_i^0(A_U) = E_i + (UN)^2 C_i(UN),
h_i^1(A_U) = E_i UN + (UN)^2 D_i(UN).                 (4)
```

Here `E_i` is the exact projector onto color `i`.  Because every `h_i^a` has
degree below `2M`, (4) is obtained by a constant invertible change among the
`m=0,...,2M-1` packets already present in T1.

Consequently, the constant-factor node surplus gives an exact spectral split
modulo `N^2`: one packet selects the value layer and the other selects the
first additive layer.  This rigorously explains why a two-additive-layers per
stage recurrence, and hence an `A/2` scale, appears in the computations.

It does **not** by itself prove (C).  The remainder in (4) is off-color and
starts at `N^2`, but multiplication by `(J-i)^k` has a nonzero constant term
on every other color.  Therefore the residual quotient is not literally a
copy of the same problem with `A` replaced by `A-2`.  Any induction which
silently makes that identification is invalid.

## 4. Exact block-Toeplitz criterion (proved)

Write

```text
H(U)=H_0+H_1 U+...+H_A U^A,
x(U)=x_0+x_1 U+...+x_q U^q.
```

Let `Phi_q` be the coefficientwise block-Toeplitz matrix of multiplication
by `H(U)`, from the coefficients of `x` to degrees `0,...,A+q`, and let `E`
embed `Q^n` as the constant output coefficient.  Then all coordinate targets
have selectors of degree at most `q` if and only if

```text
rank_Q(Phi_q) = rank_Q([Phi_q | E]).                  (5)
```

Indeed (5) is exactly `im(E) subset im(Phi_q)`.  This tests every target in
one rank comparison and avoids symbolic Smith forms and maximal minors.

The script `computations/t1_all_targets_scan.py` implements (5) over `Q`
using exact integer ranks, and separately over one finite field for pressure
tests.  Finite-field success is labelled evidence, not a proof over `Q`.

## 5. Exact rational results

For the narrow packet `K=A+1,L=2(B+1)`, exact rational ranks give the following
minimum degree valid simultaneously for **all** coordinate targets:

| `A` | values as `B=1,2,3,4,5,6` varies |
|---:|:---|
| 1 | `0,0,0,0,0,0` |
| 2 | `0,1,0,1,0,1` |
| 3 | `1,1,1,1,1,1` |
| 4 | `1,2,1,2,1,2` |
| 5 | `2,2,2,2,2,2` |
| 6 | `2,3,2,3,2,3` |

This includes all targets, rather than only `(B,A)`.  The apparent parity
formula is not asymptotically stable.  In the decisive anisotropic slice
`B=1`, the exact minima continue as

```text
A :  7  8  9 10 11 12 13 14 15 20
q :  2  3  3  4  4  4  5  5  5  7.                  (6)
```

For `B=2`, exact values for `A=7,...,13` are

```text
q : 3,3,4,4,5,5,5.                                  (7)
```

Every entry in (6)--(7) is at most `floor(A/2)`, including cases with
`A>2(B+1)`.  Thus the original small tests were not merely an `A<L` artifact.

## 6. Anisotropic modular pressure test

Over `F_1000003`, the all-target criterion (5) succeeds at

```text
q=floor(A/2)
```

for every `B=1,2,3` and every `1<=A<=20`.  These are 60 whole-target block
rank tests, including `A` much larger than `L=2(B+1)`.  They are strong
counterexample searches but not a characteristic-zero theorem: equality of
the two reduced ranks need not determine both characteristic-zero ranks.

## 7. Jet-surplus variant

The wider packet proposed for the finite-place line,

```text
K=2A+2B+2,  L=2(B+1),                                (8)
```

contains the narrow packet, so every proved or conjectural narrow selector
remains available.  Exact rational tests give constant (`q=0`) selectors for
all targets when `1<=A<=6,1<=B<=5`.  This tempting simplification breaks in
the anisotropic range: exact rational minima include

```text
(A,B)=(10,2): q=1,   (15,2): q=1,   (20,2): q=2,
(A,B)=(10,3): q=1,   (15,3): q=1.                    (9)
```

Hence (8) does not turn T1 into a constant right inverse, nor does it justify
claiming surjectivity onto the entire lifted polynomial codomain.  Its extra
columns may improve the selector degree, but the proof must still exploit the
constant-target subspace and its row relations.

## 8. Minimal-basis interpretation and exact missing lemma

The matrix has size `n x 2n`.  Its natural row labelled `(j,r)` has degree at
most `r`, suggesting total row degree `nA/2`.  If a row-reduced minimal basis
had `n` balanced complementary indices, their average would be `A/2`, exactly
the observed scale.  But the natural leading-row coefficient matrix is not
always full rank: its `(j,r;m,k)` entry is

```text
2^(mj) m^r j^k.                                      (10)
```

For `(A,B)=(4,1),(6,2),(8,3)`, its exact ranks are respectively `8<10`,
`18<21`, and `32<36`; by contrast `(3,1)` has full rank `8`.  Thus one cannot
invoke the predictable-degree property before constructing a genuine
row-reduced or shifted-Popov basis.

The general theory confirms that this is a real obligation.  De Teran,
Dopico, Mackey, and Van Dooren prove that equality of the two row-degree sums
is the *only* universal constraint on dual minimal bases; balance cannot be
deduced from the average.  Dopico and Van Dooren characterize balanced
indices by full trimmed-Sylvester rank: if that property holds, the right
minimal indices occupy only the two adjacent integers around the average.
For T1, therefore, the useful target is a structured proof of the relevant
trimmed-Sylvester ranks after a valid row reduction, not an appeal to generic
minimal-basis theory.

References:

- F. De Teran, F. M. Dopico, D. S. Mackey, and P. Van Dooren, *Polynomial
  Zigzag Matrices, Dual Minimal Bases, and the Realization of Completely
  Singular Polynomials*, Linear Algebra Appl. 488 (2016), 460--504,
  https://perso.uclouvain.be/paul.vandooren/publications/DeTeranDMV15.pdf
- F. M. Dopico and P. Van Dooren, *Robustness and perturbations of minimal
  bases II: The case with given row degrees*, Linear Algebra Appl. 576
  (2019), 268--300,
  https://perso.uclouvain.be/paul.vandooren/publications/DopicoV19.pdf

The remaining T1 lemma can now be stated sharply:

**Balanced complementary-index lemma (unproved).**  After the constant
Hermite change (2), the shifted row reduction of `H_(2M,A+1)` has every
coordinate lifting index at most `floor(A/2)` (or, for the weaker T1 needed
by the main argument, at most `C A` with an absolute `C`).

A valid proof must combine (4) with a filtered elimination showing that the
off-color `N^2` remainder cannot accumulate one full degree of `U` per color.
Generic Popov theory only bounds the sum of indices and does not supply this
balance.  Conversely, no tested exact or modular instance contradicts the
lemma.

## 9. A global second-order killer (proved)

The two-layer normal form admits a useful global refinement.  Set

```text
F(X)=product_(j=0)^B (X-j),
G(Y)=product_(j=0)^B (Y-eta_j),   eta_j=2^j.
```

Let `C_0(X)` be the polynomial of degree at most `B` with

```text
C_0(j) F'(j) = eta_j G'(eta_j).                       (11)
```

Replace it by `C=C_0+lambda F`, where `lambda in Q` is chosen outside a
finite exceptional set.  Then all numbers

```text
a_j = -C'(j)F'(j) - C(j)F''(j)/2                     (12)
```

are nonzero: changing `lambda` changes `a_j` by `-lambda F'(j)^2`.
Finally choose `E(Y)`, of degree at most `B`, by interpolation at the
`eta_j` so that

```text
E(eta_j) F'(j)^2
 = -(eta_j^2 G''(eta_j)+eta_j G'(eta_j))/2.           (13)
```

Define

```text
R(U,X,Y)=G(Y)-U C(X)F(X)+U^2 E(Y)F(X)^2.              (14)
```

This has `deg_U R=2`, `deg_X R<=2B+2`, and `deg_Y R<=B+1`.  On the `j`-th
jet branch one has the exact factorization

```text
R(U,j+t,eta_j exp(Ut)) = U t^2 rho_j(U,t),
rho_j(U,0)=a_j in Q^*.                                (15)
```

To prove it, the constant term is clear.  The coefficient of `t` in `G` is
`U eta_jG'(eta_j)` and is cancelled by (11).  The coefficient of `t^2` is

```text
U^2(eta_j^2G''(eta_j)+eta_jG'(eta_j))/2
-U(C'(j)F'(j)+C(j)F''(j)/2)
+U^2 E(eta_j)F'(j)^2,
```

which is `U a_j` by (12)--(13).  All higher terms are divisible by `Ut^2`.
Since `rho_j(U,0)` is a nonzero rational constant, `rho_j` is a unit in every
truncated ring `Q[U][t]/(t^s)`.  Thus multiplication by `R` is, locally and
simultaneously at all colors, exactly one factor of `U` plus a shift by two
additive jet layers.  This is a rigorous algebraic source of the observed
`A/2` scale, stronger than the congruence (4).

There is also a precise obstruction to turning (15) into the desired proof.
The zeroth approximation

```text
P_(i,d)=h_i^0(Y)(X-i)^d/d!
```

has the selected jet plus an error divisible by `U^2t^2` on every branch.
By (15), that error is locally `R` times a tuple divisible by `U`.  However,
lifting that tuple and multiplying by `R` consumes as many as `2B+2` extra
degrees in `X`.  Iterating the rigorous local recurrence therefore gives a
box of `X`-degree `A+O(AB)`, not the required degree `A`.  Reduction of those
extra `X` powers back into the fixed rectangle would be exactly the missing
structured syzygy/trimmed-Sylvester theorem; doing it modulo the jet ideals
without controlling degree would be circular.

The script `computations/t1_global_second_order_killer.py` constructs
`F,G,C` and checks the leading constants (12) exactly.  The argument above,
including the `E` correction, is symbolic and valid for every `A,B`; the
script is only a reproducibility aid.

## 10. Rees obstruction to compressing powers of one killer (proved)

There is a tempting but invalid next step: try to replace every power `R^r`
by a congruent representative in the fixed rectangle.  The phrase "modulo
`F,G`" must be interpreted carefully.  In the ordinary quotient

```text
Q[U,X,Y]/(F,G)
```

one simply has `R^r=0`, so the representative zero retains no jet-order
information.  The nontrivial object is the Rees/associated-graded class in

```text
I^r/I^(r+1),  I=(F,G).                               (16)
```

In this correct interpretation there is a general obstruction.

**Proposition (power-compression obstruction).**  Work over `Q(U)` and let
`r>=1`.  If `P in I^r` satisfies

```text
P = R^r mod I^(r+1),                                  (17)
```

then

```text
deg_Y P >= r(B+1),   deg_X P >= r(B+1).               (18)
```

In particular, for `r>=2` there is no representative satisfying
`deg_Y P<=2B+1`; and whenever `r(B+1)>A` there is none satisfying
`deg_X P<=A`.

**Proof of the `Y` bound.**  Reduce (17) modulo `F`.  Since `R=G mod F`, in

```text
(Q(U)[X]/(F))[Y]
```

we have

```text
P = G^r mod G^(r+1).                                  (19)
```

The polynomial `G` is monic of degree `B+1` in `Y`.  Equation (19) says that
the `G`-adic initial coefficient of `P` is one.  Euclidean division by the
monic polynomial `G` therefore forces `deg_Y P>=r(B+1)`.

For the `X` bound reduce modulo `G`.  Formula (14) becomes

```text
R=U F(-C+U E F).
```

Modulo `F`, the factor `-UC` is a unit: (11) gives `C(j) != 0` at every root
of `F`, and `U` is invertible over `Q(U)`.  Thus the `F`-adic order of `R` is
exactly one and its initial coefficient is a unit.  Reducing (17) modulo
`G` and dividing by the monic `F` gives `deg_X P>=r deg F=r(B+1)`.  QED.

The same conclusion is visible abstractly because `F,G` form a regular
sequence and

```text
gr_I Q(U)[X,Y] = (Q(U)[X,Y]/I)[f,g].                  (20)
```

The initial class of `R` is `g-UCf`; hence its `r`-th power contains both
`g^r` with coefficient one and `f^r` with a unit coefficient.  No Koszul
syzygy can delete either extreme term.

This proposition does **not** disprove T1.  The T1 quotient remembers only
the one-dimensional directional jets, where `g-UCf` vanishes to second
order; the ambient Rees module (16) also remembers the transverse conormal
direction.  It does prove that the proposed strategy "take powers of the
single global killer and reduce them modulo `(F,G)`" cannot yield the fixed
rectangle.  A successful proof must use target-dependent linear combinations
of different zigzag/Hermite packets before passing to powers, so that the
extreme `f^r,g^r` Rees components cancel across generators.  This is exactly
a multi-generator trimmed-Sylvester problem, not a one-generator Rees
reduction.

## 11. Conclusion

T1 has not yet crossed the proof gate.  What is now rigorous is:

1. its exact bivariate directional-jet formulation;
2. the two-layer confluent-Hermite normal form (4);
3. the all-target Toeplitz criterion (5);
4. the global unit second-order killer (15), together with its exact
   rectangle-closure obstruction;
5. the Rees lower bound (18), which rules out compression of powers of one
   killer while leaving target-dependent zigzag compression open;
6. the failure of both the square-packet shortcut and the wide-packet
   constant-inverse shortcut.

The new normal form reduces the conceptual gap to a specific shifted
minimal-basis balance statement.  It also supports continued work on T1:
the `A/2` bound survives exact anisotropic tests and all 60 finite-field
whole-target pressure tests, rather than being an artifact of the initial
small square grids.

## 12. Multi-generator progress after the Rees obstruction

The focused note `T1-MULTIGENERATOR-TWISTED-ZIGZAG.md` proves a further
uniform result.  Normalize the two square spectral windows as `F(U),G(U)`
with `F(0)=G(0)=I`, and put `Delta=G-F`.  The coefficient `[U]Delta`
raises the additive-jet flag by one, and its map on every adjacent graded
quotient is the same invertible color operator

```text
Q_c = D C_0 D^(-1)-C_0+cI,       c=B+1.             (21)
```

Its invertibility has a direct Euclidean-division proof in
`Q[Y]/(product_j(Y-2^j))`; it is not an extrapolation from finite ranks.
Consequently

```text
rank([U](G-F))=A(B+1).                               (22)
```

This is a genuine target-dependent two-generator zigzag inside the fixed
rectangle and cancels the common central component before iteration.  It
therefore bypasses the *principal-symbol* part of the one-killer Rees
obstruction.  It does not yet prove T1: naive composition also composes all
higher `U` coefficients and costs `O(A)` degree per layer.  The precise
remaining lemma is now a finite-horizon matrix Pade cancellation for the
whole Weyl pair, using the invertible pivots (21) without accumulating their
upper tails.
