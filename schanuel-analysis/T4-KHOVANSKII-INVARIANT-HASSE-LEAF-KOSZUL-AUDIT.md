# Khovanskii invariant Hasse leaf and Koszul determinant audit

Date: 2026-11-29

## 0. Verdict

The exponential-graph direction missing from ordinary algebraic intersection
has an exact algebraic formal model over the function field of the relation
variety.  Let

```text
G=G_a^ell x G_m^ell,
R=Q[X_1,...,X_ell,Y_1^+-,...,Y_ell^+-],
D_j=partial_Xj+Y_j partial_Yj.                       (0.1)
```

Let `q` be the prime ideal of the relation variety `V`, put `A=R/q`, and let
`F_1,...,F_ell in q` be a Khovanskii certificate.  If

```text
J=det(D_jF_i mod q) !=0 in A,                        (0.2)
```

then after localizing `A` at `J`, the truncated invariant Hasse flow

```text
G_i(H)=sum_(0<|alpha|<=T) D^alpha F_i H^alpha/alpha!
```

defines a formal coordinate change

```text
Psi_T:A_J[H]/(H)^(T+1) -> A_J[H]/(H)^(T+1),
H_i |-> G_i(H).                                      (0.3)
```

Thus the formal exponential leaf meets `V` with multiplicity one on the
Khovanskii open set.  This is a genuine positive construction: it retains
the relation prime and the exponential derivations simultaneously.

There are two sharply different determinant ledgers.

1. Expanding (0.3) on the complete truncated coordinate ring repeats `J`
   with exponent

   ```text
   e_(ell,T)=binom(ell+T,ell+1).                     (0.4)
   ```

   This is a growing multiplicity and is unusable as a once-paid owner.
2. In the completed regular local ring, the Koszul complexes on `G_i` and
   `H_i` are isomorphic.  For `ell>1`, the determinant contribution of a
   generator change cancels by

   ```text
   sum_(k=1)^ell (-1)^k binom(ell-1,k-1)=0.          (0.5)
   ```

   Hence the complete derived intersection does not repeat the Jacobian in
   its determinant line.  Finite truncation destroys regularity at the
   boundary and leaves halo homology; controlling that relative boundary is
   exactly the remaining chain-lift problem.

```text
INVARIANT HASSE LEAF OVER Q(V):                       CONSTRUCTED
KHOVANSKII FORMAL COORDINATE TRIVIALIZATION:          PROVED
FORMAL EXPONENTIAL/RELATION INTERSECTION MULTIPLICITY: ONE
FULL TRUNCATED COORDINATE JACOBIAN EXPONENT:          binom(ell+T,ell+1)
COMPLETE KOSZUL DETERMINANT REPETITION FOR ell>1:     CANCELLED
FINITE-WINDOW HALO KOSZUL HOMOLOGY:                   PRESENT
WINDOW-STABLE ONCE-PAID RELATIVE KOSZUL LIFT:         OPEN
ADELIC METRIC AT THE CHOSEN COMPLEX BRANCH:           OPEN
SCHANUEL PROVED:                                      FALSE
```

## 1. Algebraic construction of the invariant Hasse leaf

The derivations `D_i` commute.  Therefore

```text
Theta_T(f)=sum_(|alpha|<=T) D^alpha f H^alpha/alpha! (1.1)
```

is a ring homomorphism from `R` to
`R[H]/(H)^(T+1)`.  It is the algebraic Taylor expansion of the invariant
group flow

```text
X_j |-> X_j+H_j,
Y_j |-> Y_j exp(H_j) mod (H)^(T+1).                  (1.2)
```

Passing to `A=R/q`, every `F_i` has zero constant term.  Its linear term is

```text
G_i(H)=sum_j (D_jF_i mod q)H_j+O((H)^2).             (1.3)
```

After localizing at `J`, the linear matrix in (1.3) is invertible.  The
formal inverse function theorem over a `Q`-algebra recursively constructs a
unique inverse modulo `(H)^(T+1)`.  This proves (0.3).  Equivalently,

```text
(G_1,...,G_ell)=(H_1,...,H_ell)                      (1.4)
```

in the completed local ring over `A_J`.

The construction is canonical from `(q,F,D)` and is fixed before selecting a
Roy auxiliary polynomial.  Unlike an ordinary intersection on `V`, it uses
the derivations normal to `V` along the analytic exponential leaf.

## 2. Exact determinant of the naive truncated expansion

Filter the augmentation ideal of

```text
B_T=A_J[H]/(H)^(T+1)                                (2.1)
```

by total degree.  On the degree-`k` associated graded piece, (0.3) acts by
`Sym^k(M)`, where `M=(D_jF_i mod q)`.  If `M` has eigenvalues
`lambda_1,...,lambda_ell`, symmetry of the degree-`k` monomial set gives

```text
det Sym^k(M)
 =det(M)^binom(ell+k-1,ell).                         (2.2)
```

Multiplying (2.2) for `1<=k<=T` and using the hockey-stick identity yields

```text
det(Psi_T|augmentation)
 =J^sum_(k=1)^T binom(ell+k-1,ell)
 =J^binom(ell+T,ell+1).                              (2.3)
```

The nonlinear terms are filtration-upper-triangular and do not change this
determinant.  Formula (2.3) is the formal-leaf version of the repeated Smith
owner seen in labelwise `A_fin` translation: an exact local symmetry can
still repeat one arithmetic owner an inadmissible number of times.

Clearing (1.1) integrally also introduces factorials through `alpha!`.
Treating every truncated monomial as an independent determinant coordinate
therefore recreates both known bad ledgers: repeated Jacobian content and
rowwise factorial content.

## 3. Derived/Koszul cancellation

In `A_J[[H]]`, both `H=(H_1,...,H_ell)` and
`G=(G_1,...,G_ell)` are regular parameter systems.  Write

```text
G=U(H)H,       det U(0)=J in A_J^*.                  (3.1)
```

The matrix `U(H)` induces an isomorphism between their Koszul complexes.
On the degree-`k` exterior module it acts by `wedge^k U`.  The determinant
identity

```text
det(wedge^k U)=det(U)^binom(ell-1,k-1)               (3.2)
```

gives total determinant exponent

```text
sum_(k=1)^ell (-1)^k binom(ell-1,k-1)
 =-(1-1)^(ell-1)=0,       ell>1.                     (3.3)
```

Thus a full derived determinant owns the transverse intersection without
paying (2.3).  This is the useful methodology transferred from the RH-style
whole-complex bookkeeping: exteriorize the complete exact/derived object
before taking a coordinate determinant.

For `ell=1`, (3.3) equals `-1`; the single Jacobian is genuine and paid once.
For `ell>1`, cancellation concerns the determinant of the complete Koszul
complex, not an arbitrarily selected degree-zero minor.

## 4. Why finite windows still have a halo

The quotient `B_T` is not a regular local ring: top-degree monomials are
annihilated by every `H_i`.  Hence the truncated Koszul complex on `H` has
boundary homology.  The coordinate automorphism (0.3) transports that
homology exactly, but it does not make it vanish.

Passing from `T` to `T+1` moves the old boundary into the interior.  A map
which deletes the current halo is therefore not compatible with adjacent
windows, exactly as in the literal T4 translation audit.  The correct finite
object is a relative cone or filtered inverse system whose completed limit is
the regular Koszul resolution and whose boundary determinant is explicitly
retained.

This identifies a narrower constructive target:

```text
WindowStableKhovanskiiHasseKoszulLift:
  use the same relation prime q and certificate F at every T;
  realize the selected derivative/A_fin packet inside the relative Koszul
  cone for B_(T+2r)->B_T;
  carry the Spencer/Hasse commutator by a declared collar homotopy;
  cancel complete Koszul pairs before taking the selected exterior;
  retain the residual boundary Smith and metric owner once;
  bound the remaining factorial, J and localization ledger by o(nU). (4.1)
```

The formal construction proves the infinite/completed model required by
(4.1).  The finite selected-packet realization and its adelic metric remain
open.

## 5. Two-logarithm model

For `F_1=Y_1-2`, `F_2=Y_2-3`, reduction modulo `(F_1,F_2)` gives

```text
G_1(H)=2(exp(H_1)-1),
G_2(H)=3(exp(H_2)-1).                                (5.1)
```

The inverse coordinate change is

```text
H_1=log(1+G_1/2),
H_2=log(1+G_2/3).                                   (5.2)
```

at every finite truncation.  The linear Jacobian is `J=6`.  On all
monomials of positive degree at most `T`, the determinant is

```text
6^binom(T+2,3),                                     (5.3)
```

while the rank-two Koszul determinant exponent is `-1+1=0`.  This is an
exact small model of the difference between naive multiplicity replication
and derived once-payment.

## 6. Relation to exponential motives and irregular Hodge theory

The Hasse leaf is algebraic over `Q(V)` and supplies the missing formal graph
direction.  Exponential motives, exponentially twisted de Rham complexes and
rapid-decay homology provide natural global complex realizations of analogous
exponential data.  The local construction here does not assume their period
conjectures and does not identify their metrics with Hardy.

The remaining global tasks are:

1. globalize the formal leaf/Koszul object without replacing the chosen
   complex branch by an unframed exponential motive;
2. construct an integral finite realization equal to the literal T4 and
   `A_fin` maps, rather than merely an isogenous or rational realization;
3. put the chosen embedding into an adelic height formalism with a
   certificate-conditioned upper bound;
4. prove the finite-window relative cone has subcritical boundary height.

The present theorem supplies the exact local algebra and the determinant
cancellation that such a globalization must preserve.

## 7. Reproduction

Run

```powershell
python computations/check_t4_khovanskii_invariant_hasse_leaf_koszul.py
```

The checker verifies the two-logarithm formal inverse through several
truncations, the full truncated determinant exponent, the symmetric-power
formula, and the Koszul determinant cancellation.
