# All-arity Koszul determinant cancellation over the direction variety

## 1. The codimension-one normal form

Let `A` be a normal noetherian domain of characteristic zero, let `E` be a
free module of rank `n>=2`, and let

```text
theta in E^*=Hom_A(E,A).                                    (1.1)
```

Consider the contraction complex

```text
K(theta)=(Lambda^*E,i_theta).                               (1.2)
```

At a height-one prime `p`, write `A_p` as a DVR with uniformizer `pi` and
put

```text
a_p=min_i v_p(theta_i).                                    (1.3)
```

### THEOREM 1.1 -- DVR SMITH DECOMPOSITION

After unimodular changes of basis over `A_p`, the complex (1.2) is the
direct sum, indexed by subsets of an `(n-1)`-element set, of shifted
two-term complexes

```text
A_p --pi^(a_p)--> A_p.                                     (1.4)
```

Consequently:

1. every nonzero codimension-one Smith slope is `a_p`;
2. after dividing `theta` by its divisorial gcd, the complex is exact at
   every height-one prime;
3. the exponent of `pi` in the alternating determinant line is

```text
a_p sum_(j=0)^(n-1)(-1)^j binom(n-1,j)=0.                  (1.5)
```

### Proof

Over a DVR the row `(theta_1,...,theta_n)` has Smith form
`(pi^(a_p),0,...,0)`.  Write `E=A_pe_1 direct_sum E_0`.  Contraction pairs

```text
e_1 wedge eta -> pi^(a_p) eta,       eta in Lambda^j E_0,  (1.6)
```

and has no other component.  This gives `binom(n-1,j)` copies of (1.4) in
each shift `j`.  The first two assertions follow immediately, and the
alternating exponent is (1.5). QED.

Thus a varying normal component can create individual quotient slopes, but
it cannot create a total determinant divisor when `n>=2`.

## 2. Divisorial saturation

Let

```text
Delta_theta=sum_p a_p[p]                                   (2.1)
```

be the divisorial gcd of the components of `theta`.  After twisting by the
corresponding rank-one reflexive sheaf, obtain the primitive normal section
`theta_prim` whose components have no common height-one factor.

### COROLLARY 2.1 -- HOMOLOGY HAS CODIMENSION AT LEAST TWO

The homology sheaves of `K(theta_prim)` are supported in codimension at
least two.  Its determinant line is canonically trivial in codimension one.

### Proof

At every height-one localization, `a_p=0` for `theta_prim`, so Theorem 1.1
makes one component a unit and contracts the complex.  Normality identifies
rank-one reflexive data from codimension one, giving the determinant-line
statement. QED.

For the radial normal section of note 223, `Delta_theta` is fixed by the
geometry of `W` and the direction cone `D`; it does not grow with the
auxiliary degrees `L,N,T`.  It is the all-arity analogue of the explicit
Wronskian base divisor removed in note 176.

## 3. Filtered radial comparison

The associated graded of the finite radial comparison is `K(theta_R)` by
note 223.  Its homological-perturbation lift changes the contracting
homotopy by a finite unipotent series.  The global cone, Appell, and
frequency gauges used earlier are triangular with nonzero fixed diagonal.

### THEOREM 3.1 -- NO GENERIC ALL-ARITY DETERMINANT LOSS

After saturation by `Delta_(theta_R)`, the finite filtered radial comparison
has no codimension-one determinant divisor arising from the generic normal
Spencer block.  Any remaining homology is supported in codimension at least
two on the direction variety, or in the separate terminal pairing.

### Proof

Corollary 2.1 proves the assertion on the associated graded at every
height-one localization.  The perturbation and gauge matrices are filtered
automorphisms there, so they preserve acyclicity and the determinant line.
The only removed summand is the terminal boundary quotient explicitly
excluded in Theorem 3.1 of note 223. QED.

This supplies the determinant part of an all-arity replacement for the
rank-two `A_3` comparison.  It is stronger than generic-field acyclicity:
it records exactly where integral slopes can occur.

### COROLLARY 3.2 -- EXACTNESS AT THE COUNTEREXAMPLE DIRECTION

Let `D` be the direction variety of note 227.  The direction `[c]` of the
generic counterexample point is the generic point of `D`.  After divisorial
saturation, the nonterminal all-arity radial comparison is exact at `[c]`.

### Proof

The generic point of `W` maps to the generic point of the closure of its
direction image, which is `D`.  A coherent sheaf supported in codimension at
least two has zero localization at that generic point.  Apply Theorem 3.1.
QED.

## 4. Remaining maximum-slope problem

Cancellation in (1.5) is an alternating determinant statement.  A pointed
product formula needs the maximum slope of the first surviving quotient,
not merely the total determinant.  Before saturation, Theorem 1.1 shows
that every divisorial slope is the same explicit number `a_p`; after
saturation, no height-one slope remains.

At the distinguished generic direction, the remaining target is therefore
confined to:

```text
the terminal pairing
 + the arithmetic cost of twisting by Delta_(theta_R).     (4.1)
```

Since `Delta_(theta_R)` is fixed while the analytic gain tends to infinity,
its contribution is potentially negligible.  The unresolved issue is now
the global Arakelov comparison and descent of the terminal Plucker line from
the function field `K_0(D)` to a number-field coordinate to which the
archimedean product formula applies.  No conclusion about that descent or
maximum slope is asserted here.
