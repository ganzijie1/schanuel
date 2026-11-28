# MBIST marked pro-Smith envelope

## 0. Conclusion

There is a canonical marked pro-Smith **image** once the actual tower already
contains compatible marked classes.  It is the levelwise image of the marking
map and needs no choice of Smith basis or projection.  Its universal property
is an image/minimal-subtower property.

There is generally no canonical projection from the full tower onto that
image, and a scalar analytic determinant section does not manufacture the
missing marking.  In this precise sense the envelope construction itself is
tautological; the nontrivial MBIST obligations are to prove that its image is
the maximum Smith line at every level, that specialization control errors are
accounted for, and that the transition maps preserve it.

## 1. Marked towers

Let

```
... --> S_(n+1) --> S_n --> ...
```

be an inverse system of commutative rings with surjective transition maps.
A strict marked module tower is an inverse system `(N_n,rho_n)` together with
maps

```
eta_n : S_n --> N_n,       eta_n(1)=x_n,                    (1.1)
```

such that the square formed by the ring transition, `eta_(n+1), eta_n`, and
`rho_n` commutes.  Equivalently,

```
rho_n(x_(n+1))=x_n.                                        (1.2)
```

Put

```
H_n=Ann_(S_n)(x_n),        L_n=S_n x_n=im(eta_n).           (1.3)
```

Compatibility implies that the image of `H_(n+1)` in `S_n` lies in `H_n`,
so the restrictions `L_(n+1)-->L_n` are defined.  If every `S_(n+1)-->S_n`
is onto, these restrictions are onto as well.

When `N_n=M tensor_Lambda S_n` arises by specialization of a marked
`Lambda`-module, the actual `H_n` must include the control correction

```
E_n=ker((Lambda m) tensor S_n --> N_n),                     (1.4)
```

as in the marked higher-Fitting specialization theorem.  Using only the
specialization of `Ann_Lambda(m)` can define the wrong tower.

## 2. Definition and universal property

### Definition 2.1

The **marked pro-cyclic envelope** of `(N_n,x_n)` is

```
PS(N,x) = (L_n)_n = (im(eta_n))_n.                          (2.1)
```

It is a **marked pro-Smith envelope** if, at every level and every relevant
PID/DVR localization,

```
H_n = Fitt_0(N_n):Fitt_1(N_n),                             (2.2)
Fitt_k(N_n/L_n)=Fitt_(k+1)(N_n) for all k>=0.              (2.3)
```

By the finite-level theorem, (2.2)--(2.3) say exactly that `L_n` is a largest
Smith cyclic factor and a direct summand of `N_n`.  No chosen splitting is
part of Definition 2.1.

### Theorem 2.2 (existence and image universality)

For every strict marked tower, `PS(N,x)` exists and has the following
equivalent universal properties.

1. It is the image of the morphism of pro-systems
   `eta:(S_n)_n-->(N_n)_n`, computed levelwise.
2. It is the smallest sub-pro-system of `N` containing the marked section:
   if `P_n subset N_n` is a compatible sub-tower and `x_n in P_n` for all
   `n`, then there is a unique inclusion `L_n subset P_n` at every level.
3. Every factorization of `eta_n` through a monomorphism `P_n-->N_n`
   factors uniquely through `L_n-->P_n`.

It is a marked pro-Smith envelope if and only if the finite conditions
(2.2)--(2.3) hold at all levels.

### Proof

The commutative marking squares send `im(eta_(n+1))` into `im(eta_n)`, so the
levelwise images form a pro-system.  Every submodule containing `x_n`
contains `S_nx_n`, proving minimality and the image factorization property.
The last assertion is exactly the finite marked maximum-Smith theorem applied
at every level.  QED.

This is an honest universal property, but it is an image universal property,
not a reflector that canonically splits all of `N`.

## 3. Nontriviality and inverse limits

### Theorem 3.1

Let the ring maps be surjective and the marking strict.

1. The pro-object `PS(N,x)` is zero if and only if `x_n=0` eventually on a
   cofinal subsystem, equivalently `H_n=S_n` eventually.
2. If every `x_n` is nonzero, the compatible sequence `(x_n)_n` gives a
   nonzero element of `lim L_n`.  In particular `lim L_n` is nonzero.
3. More generally, because the maps `L_(n+1)-->L_n` are surjective, the tower
   is Mittag--Leffler and `lim^1 L_n=0`.

If `S_n=Lambda/I_n`, `Lambda_hat=lim S_n`, and there is a closed ideal
`H subset Lambda_hat` whose image in each `S_n` is `H_n`, then

```
lim L_n = Lambda_hat/H.                                    (3.1)
```

Without strict compatibility, nonzero levels do not imply a nonzero inverse
limit: the constant levels `L_n=Z/p` with zero transition maps have
`lim L_n=0`.

### Qualification

For a non-strict convention

```
rho_n(x_(n+1))=a_n x_n,                                    (3.2)
```

the image tower still exists, but the distinguished sequence need not define
an inverse-limit element.  Nontriviality then requires a separate
Mittag--Leffler/non-nilpotence condition on the products of the `a_n`.

## 4. Functoriality

Let a morphism of strict marked towers `f:(N,x)-->(N',x')` satisfy
`f_n(x_n)=x'_n`.  Then

```
f_n(S_nx_n) subset S_nx'_n,                                (4.1)
```

so `PS` is a functor from strict marked towers to pro-cyclic towers.  If the
morphism sends the mark to `u_nx'_n` for compatible units `u_n`, the same
statement holds after unit-framed re-marking.

The word **marked** is essential.  On unmarked modules there is no functorial
operation that selects a largest Smith summand.

## 5. Why no canonical projection exists

Although each `L_n` is a direct summand under (2.2), a retraction

```
pi_n:N_n-->L_n,          pi_n restricted to L_n = identity, (5.1)
```

is extra data.  For example, for `n>=2`, let

```
N_n=Z/p^(n-1) direct_sum Z/p^n,
L_n=0 direct_sum Z/p^n.
```

Besides the coordinate retraction, every compatible `c in Z_p` gives

```
pi_(n,c)(a,b)=b+p c a mod p^n.                             (5.2)
```

These are distinct retractions and are compatible with reduction in `n`.
Nothing in the Smith or Fitting ideals distinguishes `c=0`.  Thus the
canonical object is the included image line, not a post hoc projected
quotient.

Categorical nonexistence is stronger than this nonuniqueness.  On
`N=(F_p)^2` mark `x=e_2`.  Every retraction has

```
r(e_2)=e_2,                 r(e_1)=a e_2.
```

The marked automorphism `g(e_1)=e_1+e_2`, `g(e_2)=e_2` acts identically on
the marked line.  Naturality would require `r g=r`, but evaluation at `e_1`
gives `(a+1)e_2=a e_2`, a contradiction.  Hence there is no retraction
natural for all marked-module isomorphisms.  More generally, automorphisms
fixing `x_n` can act transitively on the set of complements.

## 6. Determinant sections do not select a line

A determinant or characteristic section is scalar data in a determinant
line.  It determines `Fitt_0` under suitable presentation hypotheses, but it
does not provide a map `S_n-->N_n`.

The obstruction already appears over a field.  Take `N=k^2`.  Its determinant
line and a nonzero volume form are preserved by `SL_2(k)`, while `SL_2(k)` has
no invariant one-dimensional subspace.  Therefore no construction depending
only on determinant data can functorially select a line in `N`.

The same argument applies to analytic determinant sections: evaluation gives
a scalar zero/order or a determinant-line vector, not a module element.
Adjugate columns can produce a candidate only after choosing a based
presentation and a distinguished row/column or covector.  Under a basis
change that extra choice changes.  A functorial construction is possible
only if the analytic object supplies, in addition to its determinant,

```
AN-M1  an actual compatible module morphism eta_n:S_n-->N_n;
AN-M2  control of its Tor error after every specialization;
AN-M3  the full higher-Fitting shift (2.3);
AN-M4  compatibility of eta_n with the tower transitions.  (6.1)
```

Under AN-M1--AN-M4, the envelope is obtained functorially as `im(eta)`.
Without AN-M1, determinant data alone cannot create it.

## 7. Counterexamples to stronger claims

### 7.1 Levelwise largest factors need not form a tower

Take two copies of `Z/p direct_sum Z/p^2`, choose the `Z/p^2` factor at each
level, and let a transition map send the upper chosen generator into the
`Z/p` factor below.  Both chosen lines are individually largest Smith
summands, but the transition does not preserve them.  A levelwise post hoc
choice is therefore not a pro-object.

### 7.2 Nonzero levels can have zero inverse limit

The tower `Z/p --0--> Z/p --0--> ...` has a nonzero cyclic Smith line at every
level and zero inverse limit.  Strict compatible marking or a separate
Mittag--Leffler hypothesis is necessary.

### 7.3 Determinant symmetry forbids an unmarked selector

For `N=(F_p)^2`, any proposed determinant-only line is moved by some matrix in
`SL_2(F_p)`, even though the determinant section is unchanged.  Hence no
unmarked determinant-functorial selector exists.

## 8. Exact status for MBIST

```
MARKED_PRO_CYCLIC_IMAGE_EXISTS                 PROVED
IMAGE_UNIVERSAL_PROPERTY                       PROVED
PRO_SMITH_IF_LEVELWISE_HIGHER_FITTING_SHIFT    PROVED
STRICT_NONTRIVIAL_INVERSE_LIMIT                PROVED
CANONICAL_RETRACTION_FROM_SMITH_DATA           FALSE
DETERMINANT_ONLY_FUNCTORIAL_MARKING             IMPOSSIBLE
ANALYTIC_ACTUAL_SECTION_AN_M1_TO_AN_M4          OPEN
UNIFORM_MBIST_PRO_SMITH_ENVELOPE                OPEN
SCHANUEL_PROVED                                 FALSE
```

The envelope is therefore **tautological as a categorical image**, but not
vacuous as an MBIST target: verifying that the actual analytic/arithmetic
marking satisfies AN-M1--AN-M4 is precisely the substantive missing theorem.
