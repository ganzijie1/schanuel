# Common-source Kummer motive as the first stage of a growing theta tower

Date: 2026-11-27

## 1. Verdict

The literal common-source Kummer motive

```text
O_{3,6}=[Z -> G_m^2],             1 |-> (3,6)          (1.1)
```

does not currently define a first RH-style growing theta stage satisfying
all of typed lift, integrality, nonvanishing, label preservation, and positive
stagewise divisibility.

The earliest theorem-level obstruction is polarization/type:

```text
rank Gr_0(O)=1,          rank Gr_-2(O)=2,
rank Gr_0(O^vee)=2,     rank Gr_-2(O^vee)=1.           (1.2)
```

A polarization isogeny `O -> O^vee` would have to preserve these ranks.
Therefore the literal motive has a perfect pairing with its Cartier dual but
no self-polarization isogeny and no canonical nondegenerate quadratic lattice
on which a standard orthogonal--symplectic Weil representation can act.

There are two standard repairs, and each fails a different first-stage gate.

1. A positive-definite auxiliary lattice gives a genuine reductive dual pair
   `O(V_B) x Mp_2`, a Weil kernel, and a nonzero theta series.  Its quadratic
   form depends only on the auxiliary polarization.  The Kummer extension
   labels `3,6`, their logarithm paths, and their common source are absent from
   every finite local Weil datum.
2. A split hyperbolic completion admits a rational torus element

   ```text
   D(3,6)=diag(3,1/3,6,1/6) in SO(2,2)(Q).            (1.3)
   ```

   This superficially retains both multiplicative labels.  But a rational
   orthogonal element merely permutes the rational vectors in the theta sum,
   so its global action is invisible by change of variables.  It also fails
   to preserve an integral self-dual lattice at `p=2,3`.  The forward and
   return lattice lengths are equal at each bad prime, giving zero net
   divisibility already at the first stage.

Archimedean Jacobi evaluation can retain `log(3)` and `log(6)` as elliptic
variables, but its finite component is trivial and it is not an integral
label-preserving lift.  Rallis nonvanishing cannot repair any of these
failures: it starts from a specified automorphic representation and local
vectors, while (1.1) supplies neither; moreover the rational-translation
label difference is identically zero before a norm formula is applied.

```text
LITERAL_OMOTIVE_CARTIER_PAIRING: PERFECT WITH THE DUAL
LITERAL_OMOTIVE_SELF_POLARIZATION: IMPOSSIBLE BY RANK
POSITIVE_DEFINITE_AMBIENT_DUAL_PAIR: CONSTRUCTIBLE
POSITIVE_DEFINITE_FINITE_LABEL_PRESERVATION: FALSE
SPLIT_HYPERBOLIC_DUAL_PAIR: CONSTRUCTIBLE AFTER ENLARGEMENT
SPLIT_TORUS_LABEL_ELEMENT: D(3,6) IN SO(2,2)(Q)
GLOBAL_THETA_SENSITIVITY_TO_D(3,6): ZERO BY RATIONAL INVARIANCE
INTEGRAL_LATTICE_PRESERVED_AT_P2_P3: FALSE
P2_FORWARD_RETURN_LENGTHS: 1 AND 1
P3_FORWARD_RETURN_LENGTHS: 2 AND 2
ARCHIMEDEAN_JACOBI_LOG_LABELS: RETAINED ANALYTICALLY
FINITE_JACOBI_KUMMER_LABELS: NOT RETAINED
RALLIS_NONVANISHING_FOR_KUMMER_SEED: NOT TYPED
FIRST_STAGE_NET_DIVISIBILITY: ZERO
GROWING_THETA_TOWER_SEED: NOT CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. First-stage contract

A strict first stage must provide one record

```text
KummerThetaStage_1:
  source_object       O_{3,6} with its common source and two path labels;
  global_field        Q;
  dual_pair           a named reductive dual pair (G,G');
  weil_kernel         one global Weil representation and Schwartz vector;
  integral_map        a map of labelled integral lattices at every finite p;
  automorphic_input   a named representation/vector produced from O_{3,6};
  lift                a convergent or correctly regularized theta integral;
  nonvanishing        a theorem applying to that particular vector;
  label_return        both log labels and the common source survive the lift;
  divisibility        a positive finite Smith/jet increment after return.
```

The stage must not replace the one source generator by two independent
generators, and it must not count the same Frobenius or lattice index once in
the Weil representation and again in its return.

## 3. The literal polarization obstruction

Deligne's Cartier duality gives a perfect biextension pairing

```text
T(O_{3,6}) tensor T(O_{3,6}^vee) -> Z(1).             (3.1)
```

This is the correct same-object owner of character evaluations
`3^r6^s` and periods `r log(3)+s log(6)`.  It is not a self-pairing of
`O_{3,6}`.  The pure weight ranks are reversed under duality as in (1.2).
An isogeny cannot change them, so no polarization isogeny exists.

Equivalently, the elementary evaluation pairing at the graded level has
shape

```text
Z x Z^2 -> Z.                                         (3.2)
```

It is rectangular.  No change of bases turns a `1 x 2` pairing into a
perfect symmetric form on one lattice.  Standard type-I theta correspondence
instead begins with nondegenerate quadratic, symplectic, or Hermitian spaces.

This is the first obstruction, before integrality or Rallis nonvanishing.
Deligne's construction of the dual and Poincare biextension is in
[Theorie de Hodge III](https://www.numdam.org/item/10.1007/BF02685881.pdf).

## 4. Positive-definite auxiliary repair

The audited construction in
`SCHANUEL-OM4-JACOBI-AUTOMORPHIC-STAGE-AUDIT.md` chooses a positive-definite
rational quadratic space `(V_B,Q_B)` and the genuine dual pair

```text
O(V_B) x Mp_2.                                        (4.1)
```

For a Schwartz vector `phi`, the global Weil kernel is

```text
Theta(g,h;phi)=sum_(x in V_B(Q)) (omega(g,h)phi)(x). (4.2)
```

When `V_B` is positive definite, the orthogonal quotient is compact and the
lift of the constant function gives a familiar nonzero theta series.  Thus
this repair can satisfy the ambient type, convergence, integral lattice, and
nonvanishing requirements.

It fails label preservation.  The construction factors through

```text
(O_{3,6}, paths, biextension) -> B.                   (4.3)
```

Changing `(3,6)` to another Kummer point while keeping `B` leaves the local
quadratic spaces, Weil representations, Schwartz vectors, conductors, and
Hecke actions unchanged.  The extension class containing the two logarithms
is not a coefficient of `Q_B`.  The common-source map `Z->G_m^2` is also not
part of (4.1).

A positive-definite rational orthogonal group has no nontrivial split real
torus capable of containing `G_m^2` as a visible split subgroup.  Therefore
the very compactness that makes the elementary nonvanishing argument easy
also prevents insertion of both multiplicative labels by a split torus.

Kudla's [Notes on the local theta correspondence](https://www.math.toronto.edu/~skudla/castle.pdf)
give the Weil representation and the orthogonal--symplectic dual-pair typing.
They do not supply the missing map (4.3) in the reverse direction.

## 5. Maximal split hyperbolic repair

To test whether a real dual pair can retain the labels, take

```text
V=H direct-sum H,
J=[0 1] direct-sum [0 1].                             (5.1)
  [1 0]            [1 0]
```

Then

```text
D(a,b)=diag(a,a^-1,b,b^-1)
```

satisfies `D(a,b)^T J D(a,b)=J`.  Hence `D(3,6)` in (1.3) belongs to
`SO(V)(Q)`, and

```text
O(V) x Mp_2                                         (5.2)
```

is a genuine reductive dual pair with a standard Weil kernel.

This is the strongest standard candidate: both algebraic labels occur in a
single rational group element.  It still has three fatal defects.

### 5.1 It forgets the common source

The torus element records two coordinates.  It does not record that the map
from the lattice is `1 |-> (3,6)`.  The same element can be written without
any source lattice at all.  Marking the generator externally does not make it
an input of the Weil representation.

### 5.2 Rational theta invariance removes the labels

For `h in O(V)(Q)`, the map `x |-> h^-1 x` is a bijection of `V(Q)`.  Thus

```text
sum_(x in V(Q)) (omega(g,h)phi)(x)
 =sum_(x in V(Q)) (omega(g,1)phi)(x),                 (5.3)
```

with the usual compatible convention for the orthogonal action.  This is the
rational invariance making the theta kernel automorphic in its orthogonal
variable.  Consequently the difference intended to detect the label,

```text
Theta(g,D(3,6);phi)-Theta(g,1;phi),                   (5.4)
```

is identically zero.  A theorem proving nonvanishing of the ambient theta
lift cannot make (5.4) nonzero.

### 5.3 The labelled torus element is not integral

On the standard hyperbolic lattice, the local elementary exponents of
`D(3,6)` are

```text
p=2: (0,0, 1,-1),
p=3: (1,-1,1,-1),
p!=2,3: (0,0,0,0).                                   (5.5)
```

Therefore the forward and return commensurability lengths are

```text
p=2:  1 and 1,
p=3:  2 and 2.                                       (5.6)
```

They have zero difference.  Clearing all denominators by multiplying the
matrix by `6` gives an integral matrix, but it is a similitude with multiplier
`36`, not an orthogonal isometry:

```text
(6D)^T J (6D)=36J,          det(6D)=6^4.              (5.7)
```

Those factors are clearing and volume costs, not divisibility gain.  There
cannot be a fixed integral lattice on which `D(3,6)` acts invertibly: an
integral lattice automorphism has algebraic-integer eigenvalues, whereas
`1/3` and `1/6` are not algebraic integers.

## 6. Jacobi and Heisenberg insertion

The Jacobi group is a semidirect product of a metaplectic group with a
Heisenberg group.  Its Schrodinger--Weil representation gives genuine Jacobi
theta series; see Yang,
[Theta Series Associated with the Weil--Schrodinger Representation](https://arxiv.org/abs/0709.0071).

At the real place one may put

```text
z_1=log(3)/(2 pi i),       z_2=log(6)/(2 pi i)        (6.1)
```

into the elliptic variable.  This retains the two chosen complex paths as an
analytic evaluation.  It does not produce a global rational Heisenberg
element: the logarithms and their winding choices are not rational additive
coordinates.  Taking all finite Heisenberg components to be zero makes the
finite Weil data label-blind.  Replacing (6.1) by the algebraic torus point
`(3,6)` has no canonical additive, integral homomorphism

```text
G_m^2 -> H(V).                                        (6.2)
```

Local `p`-adic logarithms do not fix this globally.  They require convergence
or branch choices, vanish on different torsion, and are not integral at the
bad primes in a common fixed lattice.  They also turn the common algebraic
source into separately chosen local additive coordinates.

Thus Jacobi evaluation passes analytic label retention but fails finite
label preservation and stagewise divisibility.

## 7. Nonvanishing and the Rallis formula

The Rallis inner product formula is a norm identity for a global theta lift
formed from a specified automorphic representation and specified local
Schwartz data.  Its nonvanishing consequences involve the corresponding
global `L`-value and local zeta integrals.  Gan--Qiu--Takeda establish the
general regularized formula in
[The regularized Siegel--Weil formula and the Rallis inner product formula](https://arxiv.org/abs/1207.4709).

`O_{3,6}` does not currently produce an automorphic representation of
`O(V)` or a label-sensitive restricted tensor product of Schwartz vectors.
The positive-definite constant-function lift is nonzero but label-blind.  The
split `O(2,2)` candidate has a noncompact quotient and may require the
regularized theory; more decisively, its rational label difference (5.4) is
already zero.

Accordingly the missing statement is not an unproved application of Rallis.
It is an absent typed input to which Rallis could apply.  Nonvanishing is
downstream of the label-preserving lift, and cannot replace it.

## 8. First-stage divisibility ledger

Only `p=2,3` see a nonintegral lattice movement in (5.5).  Let

```text
gain_p(h)=length(L/(L intersect hL)),
loss_p(h)=length(hL/(L intersect hL)),                (8.1)
```

with the orientation interchanged if desired.  Since `det D(3,6)=1`, the two
lengths agree.  Formula (5.6) computes them explicitly.

For the `m`-th power, the elementary exponents are multiplied by `m`, so

```text
gain_2(D^m)=loss_2(D^m)=m,
gain_3(D^m)=loss_3(D^m)=2m.                           (8.2)
```

Thus even formal iteration has zero net local divisibility.  The support is
the fixed set `{2,3}`; no growing family of inert or auxiliary primes appears.
Counting the positive exponents while omitting the negative exponents would
be exactly the forbidden omission of the return lattice cost.

The log-crystalline Frobenius factors previously found on `O_{3,6}` cannot
be added to (8.2): they are realization data on a different lattice and are
already canceled by Verschiebung.  No comparison theorem identifies them
with the local Weil-lattice movement.

## 9. Gate table

| First-stage gate | Positive-definite repair | Split hyperbolic repair | Verdict |
|---|---|---|---|
| literal typed lift from `O_{3,6}` | factors through auxiliary `B` | requires hyperbolic enlargement | fail |
| genuine reductive dual pair | yes | yes, `O(2,2)xMp_2` | ambient only |
| global Weil kernel | yes | yes | ambient only |
| common source retained | no | no | fail |
| both algebraic labels retained | only at later real evaluation | written in `D`, then rationally invisible | fail |
| both logarithm paths retained | real Jacobi evaluation only | absent from rational torus element | finite fail |
| integral self-dual lattice | auxiliary lattice yes | not stable at `2,3` | labelled fail |
| nonvanishing/Rallis | ambient theta nonzero | no Kummer automorphic input | fail for seed |
| positive stagewise divisibility | no label-sensitive divisor | gain equals return loss | fail |

The earliest failure for the literal motive is the rank obstruction to
self-polarization.  After enlargement, the earliest failure is the absence
of a label- and source-preserving functor to the finite Weil datum.  The
integrality, nonvanishing, and divisibility failures are independent later
confirmations.

## 10. What a genuine repair would require

A future first-stage theorem must construct new data, not another standard
theta evaluation:

```text
KummerWeilSeed(O_{3,6},gamma_3,gamma_6):
  a global quadratic/symplectic object depending on the Kummer extension,
  not merely on its graded polarization;
  an integral local model retaining one source and two character labels;
  a Schwartz vector whose finite components vary with the same labels;
  a nonzero automorphic representation canonically produced from that data;
  a local theorem giving strict divisibility after the inverse lattice map;
  a return to the same CommonRoy owner without recounting F/V or boundary.
```

Standard Cartier duality supplies the pairing but not this functor.  Standard
Weil representation theory supplies the kernel after a quadratic space is
given but not the Kummer-sensitive quadratic space.  Standard Rallis theory
supplies a norm identity after an automorphic input is given but not that
input.  The missing arrow is therefore a new theorem-level interface.

## 11. Reproduction

Run

```text
python computations/check_t4_common_source_kummer_first_theta_stage.py
```

The checker verifies:

```text
the rank obstruction between O_{3,6} and its Cartier dual;
D(3,6)^T J D(3,6)=J and det D=1;
the exact p=2,3 local elementary exponents;
equality of forward and return lattice lengths at every stage power;
the clearing similitude and its determinant cost;
the rational bijection underlying theta-sum invariance;
the label blindness of the graded pairing data.
```

