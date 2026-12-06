# Exact parity factorization of the cutoff-two automaton

## 1. Four states

For a source column `(e,r,k,ell)` define its leading collision labels

```text
w=r+k+ell,       m=e+k-ell.                     (1.1)
```

For a terminal row use `(q,n)`.  The four source and row states are

```text
(w mod 2,m mod 2),       (q mod 2,n mod 2).      (1.2)
```

Let `A_h` be the amplitude-order-`h` coefficient matrix of note 131.

### THEOREM 1.1 -- PARITY SELECTION LAW

Every nonzero entry of `A_h` satisfies

```text
q = w+h mod 2,       n=m mod 2.                  (1.3)
```

Consequently `A_0` and `A_2` preserve both state bits, while `A_1` flips
only the first bit.  The second bit is an exact conserved angular parity.

### Proof

A contribution to amplitude order `h` has spectral indices `u,v` satisfying

```text
q-r-h=u+v,       n-e=u-v.                       (1.4)
```

The oddness of `tanh` gives

```text
u=k mod 2,       v=ell mod 2.                   (1.5)
```

Reducing (1.4) modulo two and using (1.1) proves (1.3).

## 2. Two polynomial matrix factors

Order rows by `n mod 2` and columns by `m mod 2`.  The pencil

```text
M(lambda)=A_0+lambda A_1+lambda^2 A_2           (2.1)
```

is the direct sum

```text
M_even(lambda) direct_sum M_odd(lambda).         (2.2)
```

Within either summand, order by the first state bit.  It has the exact form

```text
[ D_0+lambda^2 D_2       lambda B_- ]
[ lambda B_+             E_0+lambda^2 E_2 ].     (2.3)
```

The diagonal blocks preserve radial parity and the off-diagonal blocks flip
it.  Formula (2.3) is the finite cutoff-two realization of the four-state
automaton proposed in note 127.

This is stronger than an observed sparsity pattern: it holds for every `L`
and follows directly from parity of the exact power series.

## 3. State dimensions and internal homology

The checker

```text
tools/analyze-tanh-amplitude-smith.py --state-profile
```

computes every block rank.  Up through `L=3`, every diagonal `A_0` state
block has maximal rectangular rank.  At `L=4`, two blocks acquire internal
homology:

```text
state    rows  columns  rank  kernel  cokernel
(0,0)     503    609     494    115       9
(1,0)     510    404     404      0     106
(0,1)     498    406     406      0      92
(1,1)     514    606     506    100       8.      (3.1)
```

Thus the leading nullity is not determined only by row/column imbalance.
The 9- and 8-dimensional internal terms must be matched with the finite
vertex corrections of the parity Koszul complex in note 64.

## 4. Sector Smith strings

Over `F_1000003`, the exact tail profiles in the two angular-parity sectors
are

```text
L=1: even 2,0;             odd 4,0;
L=2: even 16,2,2,0;        odd 18,0;
L=3: even 50,1,1,0;        odd 48,0;
L=4: even 115,10,2,2,1,0;  odd 100,10,2,0;
L=5: even 211,20,2,2,0;    odd 183,21,1,1,0.     (4.1)
```

Adding the profiles componentwise recovers note 131.  The first nontrivial
long strings occur in the even angular sector, but by `L=4` both sectors
participate.

## 5. Algebraic target

### TARGET PARITY-BLOCK MATRIX FACTORIZATION

Construct bases in which the two off-diagonal maps `B_+,B_-` and the
diagonal second-order corrections satisfy, on the successive `A_0`
homology spaces, the quadratic-cone relations

```text
phi psi=psi phi=(AC-B^2)I                         (5.1)
```

from note 63, with the finite rectangle corrections of note 64 included.
Then the Smith strings are the finite zigzags of this two-periodic complex.

The selection law and direct-sum factorization are now proved.  The missing
content is the basis-level identification of the induced obstruction maps
with `phi,psi`; equality of dimensions alone is insufficient.
