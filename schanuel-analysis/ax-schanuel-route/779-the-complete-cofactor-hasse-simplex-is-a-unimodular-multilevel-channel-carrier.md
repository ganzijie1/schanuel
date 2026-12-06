# 779. The complete cofactor Hasse simplex is a unimodular multilevel channel carrier

Note 775 embeds two coefficient channels in the value/first-Hasse-jet flag
of one scalar section.  The same construction works in every order and gives
the exact universal interface requested by multilevel theta lifting.

## 1. Complete Hasse translation

Let `R` be a commutative ring, `U` a finite free `R`-module, and

```text
F(t)=sum_(j=0)^T u_j t^j,       u_j in U.                 (1.1)
```

At a centre `a`, define the Hasse coefficients by

```text
F(a+X)=sum_(q=0)^T H_a^[q](F) X^q.                       (1.2)
```

Then

```text
H_a^[q](F)=sum_(j=q)^T binom(j,q)a^(j-q)u_j.             (1.3)
```

### THEOREM 1.1 -- MULTILEVEL UNIMODULARITY

The map

```text
P_(a,T):(u_0,...,u_T)
        |->(H_a^[0]F,...,H_a^[T]F)                       (1.4)
```

is an `R[a]`-module automorphism.  In the degree order its matrix is upper
triangular with diagonal one, so

```text
det P_(a,T)=1.                                           (1.5)
```

Its inverse is Hasse translation by `-a`:

```text
u_j=sum_(q=j)^T binom(q,j)(-a)^(q-j) H_a^[q](F).         (1.6)
```

### Proof

Equation (1.3) is the binomial theorem.  The diagonal coefficient is
`binom(q,q)=1`.  Substituting `t=X-a` into (1.2) gives (1.6), proving the
inverse over the same integral polynomial ring.  QED.

For `rank U=s`, the determinant remains one: the map is the tensor product
of `P_(a,T)` with `I_s`.

## 2. Circuit realization

Take the etale cofactor coordinate

```text
t=C_i/C_j                                                (2.1)
```

from Note 434.  The coefficient module

```text
U tensor span{1,t,...,t^T}                               (2.2)
```

consists of scalar sections on the circuit chart.  The complete Hasse jet
at one algebraic centre recovers all `T+1` channel vectors primitively.
Poles of `t` require only the fixed divisor twist already charged in Note
775.

Thus an arbitrary finite tower of theta/Kummer channel modules can be
placed in one scalar jet packet without:

1. a second-centre distance determinant;
2. a Vandermonde determinant;
3. a factorial denominator; or
4. loss of source rank under diagonal coefficient sharing.

This is the all-level version of the two-channel Fitting split in Note 765.

## 3. Why this does not contradict the terminal-factorial audit

The determinant-one statement concerns polynomial degree in the **cofactor
coordinate** `t`.  The rows (1.2) are integral Hasse coefficient maps on the
source lattice (2.2).

The obstruction of Notes 271 and 319 concerns a different variable: high
radial/analytic Taylor orders of the selected exponential small-value
function.  Replacing an ordinary radial derivative of order `S` by its
Hasse normalization still introduces `1/S!`, and a partial terminal minor
still carries the row-dependent factor

```text
product_(S in terminal set) S!.                           (3.1)
```

The cofactor Hasse simplex removes factorials from the **carrier channel
allocation**; it does not remove (3.1) from the analytic residual line.
This separation prevents double counting.

## 4. Gauge audit at all levels

Let `D=diag(S_0,...,S_T)` be separated arithmetic channel maps.  Transport
through (1.4):

```text
D_H=P_(a,T) D P_(a,T)^(-1).                               (4.1)
```

Because `P_(a,T)` is unimodular, `D_H` is integrally isomorphic to the
external direct sum.  Hence

```text
det D_H=product_q det S_q,                                (4.2)
```

but no new linking class is created.  Exactly as in Note 776, a positive
same-line slope requires a connection/non-normal-function term not removable
by this gauge.

## 5. Revised multilevel target

The coefficient interface is now closed in every finite order.  A valid
multilevel theta lift must add a column `alpha_exp` and cofactor cosection
`beta` such that, after writing the channel complex in the primitive Hasse
basis (1.4), the first nonzero divided linking class

```text
beta D_H^(-1) alpha_exp                                   (5.1)
```

is neither a unit pivot nor an old-image class and retains a positive
finite-place divisor on the selected residual line.

The benefit of (1.4) is diagnostic: any valuation visible when
`alpha_exp=0` is external channel content and must be subtracted.  Only the
additional class (5.1) can cross the terminal factorial wall.

## Status

- `THEOREM`: every finite multilevel coefficient tower embeds primitively in
  one scalar cofactor-Hasse jet packet with determinant one.
- `THEOREM`: this carrier introduces no centre-distance, Vandermonde, or
  carrier-factorial cost.
- `NO-GO`: conjugating separated blocks through the carrier remains a gauge.
- `OPEN`: construct the nonsplit exponential linking column and prove its
  finite-place slope exceeds the radial terminal factorial content.

