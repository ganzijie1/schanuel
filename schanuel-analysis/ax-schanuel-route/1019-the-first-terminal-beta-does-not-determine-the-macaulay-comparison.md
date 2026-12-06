# The first actual terminal beta gives descent but does not determine the Macaulay comparison

## Status

`EXACT SMALL-L COMPUTATION` for the literal `L=2` Hermite terminal
presentation; `PARAMETER-DEPENDENCE THEOREM` for the relative-Hom/Macaulay
map; `PRECISE MISSING INPUT` for the first circuit computation.

This note inserts the terminal map of Note 1017 into the acceptance problem
of Notes 992, 995, 996, and 1000.  It corrects the formerly true statement
that no finite endpoint matrix was available: the last Ferrers-to-terminal
boundary matrix is now explicit.  It also proves that this new matrix is not
the missing endpoint-to-circuit comparison.

## 1. The actual `L=2` terminal presentation

Let `Q_2=14`, and retain the notation of Notes 1004 and 1017.  The actual
Ferrers critical states give

```text
beta_2:S_2 -> H_*,             dim S_2=6,
J_*:H_* -> P_2=V_2/im(J_<),    dim P_2=17.              (1.1)
```

Every column of `beta_2` is the terminal restriction of a genuine rational
Hermite relation.  Consequently

```text
J_* beta_2=0 in P_2.                                    (1.2)
```

The literal computation gives the sharper rank ledger

```text
rank(beta_2)=6,
rank(J_* beta_2 before quotienting by im(J_<))=6,
rank(J_* beta_2 in P_2)=0.                               (1.3)
```

Thus none of the six terminal columns vanishes by coordinate deletion; all
six vanish only after using their preterminal tails.  This is exactly the
chain-map assertion of Note 1017 and the restriction-defect phenomenon of
Note 1004.

The centered anchor has rank gain one over `im(J_<)`, so

```text
0 != [a_2] in P_2.                                      (1.4)
```

In particular `beta_2` does not produce the anchor: its image is killed in
the quotient in which the anchor survives.

The checker establishes (1.3)--(1.4) independently modulo `1000003` and
`1000033`.  The columns are the rational formulas already checked as exact
Hermite relations, and a nonzero maximal minor modulo either prime proves
their characteristic-zero independence.

## 2. What beta contributes to relative Hom

At the terminal end the Hermite complex is

```text
S_2 --beta_2--> H_* --J_*--> P_2.                        (2.1)
```

Suppose a candidate circuit comparison is specified on the quotient,

```text
Psi_2:P_2 -> D_N(I).                                     (2.2)
```

Then its boundary condition on `S_2` is automatic:

```text
Psi_2 J_* beta_2=0.                                      (2.3)
```

Equation (2.3) is useful: it proves that the new terminal attachment causes
no further relative-Hom obstruction.  But it supplies **zero coefficients**
of `Psi_2`.  After passing to `P_2`, every one of the six columns becomes
the zero vector.  Therefore the terminal beta can constrain a proposed map
to descend; it cannot identify a Hermite endpoint coordinate with a
monomial-dual coordinate of `D_N(I)`.

For the full cone problem of Note 1000, `beta_2` is only the last block of
the formerly denoted `kappa_2`.  The other filtered blocks, the target
Koszul differential, and the coefficient comparison are still required.

## 3. A parameter-dependence theorem

The failure to determine `Psi` is not a matter of insufficient computer
power.  It is formal.  Keep the entire Hermite presentation (2.1) fixed and
consider two possible circuit targets in

```text
A_2=k[a][x,y]/(x,y)^3,
```

with monomial order

```text
1,x,y,x^2,xy,y^2.                                       (3.1)
```

### Positive-dimensional target

For

```text
I_a=(y-a x),                                             (3.2)
```

the full degree-two Macaulay rows are `F,xF,yF`.  The functional

```text
lambda_a=(0,0,0,1,a,a^2)^t                              (3.3)
```

annihilates all three rows and satisfies

```text
lambda_a(x^2)=1.                                        (3.4)
```

It is coefficient extraction on the formal line `y=a x`.  Hence any chosen
endpoint line in `P_2` admits a normalized map to this inverse-system ray.
But the entries in (3.3) vary with the omitted circuit parameter `a`.

### Isolated target

For

```text
I_0=(x,y),                                               (3.5)
```

the full Macaulay row space contains every positive-degree monomial in
(3.1).  The affine system

```text
M_2(I_0) lambda=0,       lambda(x^2)=1                  (3.6)
```

is inconsistent.  No pointed `Psi` exists.

Both targets use exactly the same matrix `beta_2`.  One admits a pointed
map and the other does not; even on the admitting branch its coefficients
depend nontrivially on `a`.  Therefore:

### Theorem 3.1 -- terminal-data insufficiency

The Hermite data `(J_<,J_*,beta_2,a_2)` do not determine either existence
or entries of a pointed Macaulay comparison.  No algorithm whose input is
only these matrices can compute the actual circuit `Psi_2`.

This is the finite linear-algebra form of Note 996's requirement for a
circuit parameter.  Supplying a positive-dimensional parameter in advance
constructs the ray; supplying an isolated ideal proves that no such ray can
exist.  The arithmetic argument must force the former outcome from data
that are genuinely coupled to the circuit, rather than choose it as a
model.

## 4. The exact next input

There are two progressively stronger computable tests.

### One-level pointed test

For a first actual Macaulay calculation one must supply:

1. local circuit coordinates `z_1,...,z_d` and a truncation order `N`;
2. every Taylor coefficient of each circuit generator `F_i` through order
   `N`, hence the full matrix `M_N(F)` of all allowed monomial multiples;
3. a framed comparison matrix

   ```text
   Gamma_(2,N):P_2 -> (A/m^(N+1))^*,                    (4.1)
   ```

   or enough prescribed associated-graded entries to solve for it; and
4. a specified degree-`N` monomial on which the anchor image is required to
   take the value one.

Then the literal first test is

```text
M_N(F) Gamma_(2,N)=0,
Gamma_(2,N)([a_2])(z^alpha)=1.                           (4.2)
```

The beta equation is already guaranteed by (1.2).

The matrix `M_N(F)` alone is not enough to identify the adelically estimated
Hermite cofactor with a Macaulay functional: without (4.1), an arbitrary
inverse-system vector could be chosen after the fact.

### Full relative-Hom/contraction test

For equations (6.1) of Note 1000 one additionally needs the remaining
filtered blocks of `kappa_2`, the target dual-Koszul differential, the next
level endpoint transition, and the multiplication/contraction matrices.
Those data test whether the same framed comparison is a chain map and
belongs to one inverse-system ray.

Neither the cited notes nor the current terminal checker specifies the
Taylor matrix in item 2 or the comparison in item 3 for the hypothetical
minimal exponential circuit.  Consequently an unconditional numerical
`Psi_2` would necessarily insert an unproved model ideal or an arbitrary
coordinate identification.

## 5. Verification

Run

```text
python tools/check-terminal-beta-relative-hom-small.py
```

It constructs the literal `L=2` Ferrers/Hermite terminal columns, verifies
(1.3)--(1.4) over two prime fields, and checks symbolically over `Q(a)` that
(3.3) solves the full truncated Macaulay equations while (3.6) is
inconsistent.

