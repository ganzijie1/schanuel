# Explicit character-residue bases on the A3 cover

## 1. Four residues inside each character module

Work after adjoining a primitive fourth root of unity. Put

```text
S=O'[[U,V]],       B=O'[[a,b]],
U=a^4,             V=b^4,
sigma(a)=i a,      sigma(b)=i^(-1)b.            (1.1)
```

For `j,r in {0,1,2,3}`, define

```text
p(j,r)=the representative of j+r modulo 4 in {0,1,2,3},
e_(j,r)=a^p(j,r) b^r.                           (1.2)
```

### THEOREM 1.1 -- CHARACTER-RESIDUE BASIS

For every `j`,

```text
M_j={f in B:sigma(f)=i^j f}
   =direct_sum_(r=0)^3 S e_(j,r).               (1.3)
```

### Proof

The character of `e_(j,r)` is
`p(j,r)-r=j mod 4`. Every monomial of character `j` has exponents
`p+4A,q+4B`; reducing `q` modulo four gives a unique `r`, and the character
condition forces `p mod 4=p(j,r)`. The remaining powers are `U^A V^B`.
Distinct residue pairs give independent monomials over `S`. QED.

For `j=0`, (1.3) is exactly

```text
1, eta, eta^2, eta^3,       eta=ab.             (1.4)
```

Thus note 173 remains correct: the four power residues are not the four
character modules. They are the four `S`-residues **inside `M_0`**. The
new point is that every `M_j` has a parallel four-residue basis.

## 2. Exact companion matrices

Let `C_j` be multiplication by `eta` on the basis (1.2). Then:

```text
C_0: e_0->e_1->e_2->e_3->UV e_0;

C_1: e_0->e_1->e_2->U e_3->V e_0;

C_2: e_0->e_1->U e_2->e_3->V e_0;

C_3: e_0->U e_1->e_2->e_3->V e_0.             (2.1)
```

Here the character index `j` is fixed and the subscripts denote `r`.

### COROLLARY 2.1

```text
C_j^4=UV I_4=eta^4 I_4                         (2.2)
```

for every `j`.

### Proof

Multiplication by `ab` raises both exponents by one. Crossing exponent four
in `a` contributes `U`; crossing exponent four in `b` contributes `V`.
The list (2.1) follows directly, and one full cycle crosses each boundary
once. QED.

This is the corrected companion law: multiplication by `eta` preserves
character and cycles the four internal residues.

## 3. Explicit fractional-ideal comparison

Let

```text
h(j,r)=floor((j+r)/4).
```

Then

```text
a^j eta^r=U^h(j,r) e_(j,r).                    (3.1)
```

Equation (3.1) gives the formerly missing maps from power-residue strings
to fractional-ideal representatives of `M_j`: one divides by the displayed
power of `U` exactly when the `a` exponent wraps. The compensating `U` and
`V` arrows are precisely those in (2.1), so every fourth composite is
`UV` on the nose.

The standard two-generator presentation of `M_j` and its `2 by 2` matrix
factorization are obtained by grouping the basis vectors on the two sides
of the `U` and `V` wrap arrows. Hence (1.3)--(3.1) give an explicit
`S`-linear realization of the same MCM module, not an identification based
only on matching four labels.

## 4. Koszul compatibility

Multiplication by `a^P` or `b^Q` sends a monomial basis vector `e_(j,r)` to
one basis vector in character `j+P` or `j-Q`, multiplied by an explicit
monomial `U^A V^B`. Therefore the equivariant rectangle Koszul maps of note
144 become monomial matrices in the bases (1.2).

All Koszul squares commute exactly because they are multiplication maps in
the commutative ring `B`. Character projection is already built into the
bases. Consequently:

### THEOREM 4.1 -- RESIDUE-TO-MCM MODULE COMPARISON

The power-residue companion strings, all four character modules, and the
character-projected rectangle Koszul complex admit explicit simultaneous
`S`-bases in which every arrow is a monomial matrix and (2.2) holds
strictly. This closes clauses 1--3 of `RESIDUE-TO-MCM COMPARISON` in note
173 at the unfiltered module level.

## 5. Remaining filtered clause

The bases (1.2) do not by themselves prove that the terminal radial row
filtration chooses the same endpoints in each companion cycle. The only
remaining clause of note 173 is now:

### TARGET 5.1 -- TERMINAL FILTRATION MONOTONICITY

Under (1.2), prove that the selected terminal lower set intersects every
monomial Koszul/companion string in an initial or final interval. Then its
associated-graded comparison matrix is triangular with diagonal entries
units times the explicit boundary monomials `U,V`.

The staircase-hole theorem of note 172 proves that failure of interval
monotonicity can occur only in its single exceptional edge layer. Thus the
old residue-to-MCM gap has been reduced from an unspecified module
intertwiner to one finite endpoint allocation in that layer.

### Later resolution

Notes 196--197 close the exceptional-hole residue, sign, and unit cocycle.
Note 220 closes global missing-edge saturation, and note 221 combines these
facts to prove terminal filtration monotonicity and the integral consecutive-
Jacobi-band identification.
