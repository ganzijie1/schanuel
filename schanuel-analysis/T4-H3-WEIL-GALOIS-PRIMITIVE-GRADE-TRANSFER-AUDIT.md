# Weil/Galois transfer of a primitive theta component to exact grade one

Date: 2026-11-28

## 0. Verdict

Finite quadratic modules, Weil representations, vector-valued Jacobi theta
decomposition, and cyclotomic Galois symmetry can sometimes move a
**primitive residue label** to the label `1`.  They do not, by themselves,
move an **exact integral grade** `d` to the exact grade `1`.

The strongest favorable cyclic statement has two extra hypotheses:

1. a Galois similitude identifies the conjugate Weil representation with the
   original one; and
2. the particular vector-valued modular/Jacobi form is fixed by this
   semilinear identification.

Even then one obtains an identity between residue components such as

```text
H_r(q)=sum_(d == r mod M) C_d(q),
```

not an identity with `C_1(q)`.  A quantitative tail estimate is still needed
to remove all `C_(1+kM)` with `k != 0`.  At a fixed real heat parameter, formal
nonvanishing supplies no quantitative lower bound.

```text
FINITE_QUADRATIC_MODULE_SEES_EXACT_GRADE:             FALSE
WEIL_ISOMETRY_TRANSITIVE_ON_PRIMITIVE_LABELS:         FALSE_IN_GENERAL
GALOIS_SIMILITUDE_TRANSITIVE_FOR_CYCLIC_UNIT_LABELS:  POSSIBLE_CONDITIONALLY
AMBIENT_REPRESENTATION_SYMMETRY_FIXES_GIVEN_FORM:     FALSE_WITHOUT_DESCENT
RESIDUE_COMPONENT_DETERMINES_EXACT_GRADE_ONE:          FALSE_WITHOUT_TAIL
FORMAL_NONZERO_IMPLIES_FIXED_T_LOWER_BOUND:            FALSE
WEIL_GALOIS_ENDPOINT_TRANSFER:                         OPEN_WITH_EXPLICIT_GAPS
SCHANUEL_PROVED:                                       FALSE
```

## 1. What the standard theorems actually act on

Let `(D,Q)` be a finite quadratic module and

```text
B(x,y)=Q(x+y)-Q(x)-Q(y).
```

The Weil representation acts on the group algebra `C[D]`.  Up to the usual
signature convention, its generators have the form

```text
rho(T)e_x = exp(2 pi i Q(x)) e_x,
rho(S)e_x = kappa/sqrt(|D|) sum_y exp(-2 pi i B(x,y)) e_y.   (1.1)
```

Thus `T` is diagonal and `S` is a finite Fourier transform.  Neither operator
is an operator on exact integer grades.

For a scalar Jacobi form of integral index `m`, theta decomposition has the
schematic form

```text
phi(tau,z)=sum_(mu mod 2m) h_mu(tau) theta_(m,mu)(tau,z),
theta_(m,mu)=sum_(r == mu mod 2m) q^(r^2/4m) zeta^r.         (1.2)
```

The label `mu` records a congruence class.  Equation (1.2) deliberately
collects every `r=mu+2mk`; it does not isolate the coefficient of `zeta^1`.
The lattice-index and vector-valued versions have the same discriminant-group
feature.

The sources audited for these facts are:

- F. Stroemberg, *Weil representations associated to finite quadratic
  modules*, especially the definition and explicit generator/matrix formulae:
  <https://arxiv.org/abs/1108.0202>.
- B. Williams, *Remarks on the theta decomposition of vector-valued Jacobi
  forms*, for theta decomposition with lattice index and Weil
  representations: <https://arxiv.org/abs/1806.03324>.
- N.-P. Skoruppa, *Jacobi Forms of Critical Weight and Weil
  Representations*, for the Jacobi/Weil-representation correspondence:
  <https://arxiv.org/abs/0707.0718>.

These are representation/decomposition theorems.  They are not coefficient
lower-bound theorems.

## 2. Isometries do not generally send every primitive label to one

An isometry `g in O(D,Q)` permutes basis vectors by `e_x -> e_(gx)` and is
compatible with the Weil representation.  To send `x` to `1`, the two labels
must at least have equal order and equal `Q`-value.  Primitivity alone does not
imply this.

For an explicit example, take

```text
D=Z/5Z,                 Q(x)=x^2/5 mod Z.             (2.1)
```

Every group automorphism is multiplication by a unit `u`.  It is an isometry
only if

```text
u^2 == 1 mod 5.
```

Hence the isometry group is `{+1,-1}`.  Its nonzero orbits are

```text
{1,4}, {2,3}.                                             (2.2)
```

All four labels are primitive, but no isometry sends `2` to `1`.

The same obstruction persists in general: an orthogonal orbit is finer than
the set of elements of a given additive order.

## 3. What cyclotomic Galois enlarges, and what it does not

Let `sigma_a` send a primitive level-`N` root of unity to its `a`-th power.
Applying `sigma_a` to the root-of-unity entries of (1.1) replaces `Q` and `B`
by `aQ` and `aB`.  With the corresponding Galois-conjugate Weil index (and up
to the harmless scalar/convention in the metaplectic normalization), it gives
the representation attached to the scaled quadratic module:

```text
sigma_a(rho_Q) ~= rho_(aQ).                              (3.1)
```

It is therefore not an automorphism of `rho_Q` on the nose.

It returns to the original quadratic module only when there is a similitude
`g` satisfying

```text
Q(gx)=a Q(x) for every x in D.                           (3.2)
```

In the cyclic example (2.1), multiplication by any unit `u` is a similitude
with multiplier `a=u^2`.  Consequently the **Galois-similitude group**, unlike
the isometry group, can move any primitive cyclic label to `1`.

This is a genuine positive observation, but it is an ambient representation
statement.  If `H=(H_x)_(x in D)` is a particular vector-valued modular form,
the operation produces another form

```text
H | (sigma_a,g).
```

To conclude `H_x=H_(gx)`, one still needs a rational descent or eigenvector
statement proving that this particular `H` is fixed by the semilinear action.
The Weil representation alone supplies no such fixedness.

If all Fourier coefficients of `H_x` are rational or integral, coefficientwise
Galois acts trivially on them.  It cannot permute component labels without an
additional identity connecting the Galois action to `g`.  If the coefficients
are cyclotomic, Galois may permute them, but it need not preserve positivity or
Archimedean size.

## 4. Exact grade has an integral obstruction

Let `L^+` be the augmented lattice and let

```text
p:L^+ -> Z
```

be the primitive homomorphism recording exact grade.  Suppose an integral
lattice automorphism `G` uniformly scaled grades, so that

```text
p o G = u p.                                             (4.1)
```

Because `G` is unimodular and `p` is primitive, `p o G` is primitive.  The
homomorphism `u p` is primitive only for `u=+1` or `u=-1`.  Therefore

```text
an integral automorphism cannot send every exact grade-d fiber to grade one
by multiplication with d^(-1), unless |d|=1.             (4.2)
```

Reduction modulo `M` evades (4.2) only because it forgets the integer grade.
That loss of information is exactly the remaining problem.

## 5. A residue component can hide an arbitrarily small grade-one term

Write the positive exact-grade masses as `C_d(t)` and define

```text
H_1(t)=sum_(d == 1 mod M) C_d(t)
      =C_1(t)+sum_(k != 0) C_(1+kM)(t).                  (5.1)
```

For any `epsilon>0`, the assignment

```text
C_1=epsilon,   C_(1+M)=1,   all other C_d=0             (5.2)
```

has `H_1=1+epsilon` while `C_1=epsilon`.  Thus even an exact lower bound for
the residue component gives no lower bound for grade one.

For the anchored Jacobi theta in the endpoint reduction, a viable conclusion
would require a bound of the form

```text
H_1(t) >= L(t),
sum_(k != 0) C_(1+kM)(t) <= U(t),
L(t)-U(t) >= exp(-o(s^2)).                               (5.3)
```

The finite quadratic module and the Weil representation provide neither
inequality in (5.3).  The second is an Archimedean lattice-tail problem.

## 6. Modular transformations do not compare components at the same `t`

At `tau=it`, the `S` transformation relates the theta vector at `it` to the
theta vector at `i/t`:

```text
Theta(i/t) = scalar(t) rho(S) Theta(it).                 (6.1)
```

It is a dense Fourier mixture, with phases and possible cancellation, and it
changes the heat parameter.  The `T` transformation changes `tau` to
`tau+1`.  Hence modularity does not provide a same-`t`, componentwise positive
transport from an arbitrary primitive component to component `1`.

## 7. Formal q-series versus evaluation at a real heat parameter

Three statements must not be conflated:

```text
(A) H_mu is not the zero formal q-series;
(B) H_mu(q_0) is nonzero at one fixed real q_0;
(C) |H_mu(q_0)| has the required quantitative lower bound. (7.1)
```

In general `(A)` does not imply `(B)`: the rational polynomial `1-2q` is a
nonzero formal series but vanishes at `q=1/2`.  Even when positivity makes
`(B)` automatic, `(A)` gives no useful version of `(C)`.

Moreover, an abstract field automorphism is not a continuous automorphism of
an evaluated infinite series at a transcendental real `q_0`.  Evaluation may
be transported only after proving a coefficientwise identity between
convergent series.  Cyclotomic norms apply to algebraic numbers; a theta value
at `q_0=exp(-pi t)` is not automatically algebraic.

P. Anamby's nonvanishing theorem proves, under its level and squarefree-index
hypotheses, the existence of a nonzero primitive theta component of a nonzero
Jacobi form: <https://arxiv.org/abs/2104.00401>.  It proves an `(A)`-type
statement for some component.  It does not select component `1`, isolate an
exact grade, or prove `(C)` at the endpoint heat parameter.

## 8. Exact conditional theorem that would make the route work

The following package would be sufficient.

**Conditional transfer lemma.**  Assume:

1. the endpoint theta is proved to be a Jacobi/vector-valued modular form for
   a specified finite quadratic module;
2. a Galois similitude sends a known primitive label `r` to `1`;
3. the particular endpoint theta vector is fixed by that semilinear action,
   with no uncontrolled scalar;
4. the resulting residue component satisfies `H_1(t)>=L(t)` at the same `t`;
5. the off-grade tail satisfies the second inequality in (5.3).

Then positivity and (5.1) give

```text
C_1(t) >= L(t)-U(t).                                    (8.1)
```

This separates the open obligations cleanly:

```text
JACOBI_REALIZATION_AND_LEVEL:       not yet discharged here;
SEMILINEAR_DESCENT_OF_THE_FORM:     not supplied by Weil theory;
SAME_t_QUANTITATIVE_COMPONENT_BOUND:not supplied by formal nonvanishing;
EXACT_GRADE_TAIL_REMOVAL:           Archimedean lattice estimate still open.
```

## 9. Relation to the existing primitive-grade no-go

The companion audit `T4-H3-PRIMITIVE-GRADE-TRANSFER-NOGO-AUDIT.md`
constructs a genuine Gaussian heat-kernel example where two primitive
characters differ by `exp(-Theta(s^2))`.  The present audit explains why Weil
and Galois language does not remove that example: a unit relabeling of the
finite character group need not be a low-distortion symmetry of the metric
theta data, and residue-label transport still does not isolate exact grade
one.
