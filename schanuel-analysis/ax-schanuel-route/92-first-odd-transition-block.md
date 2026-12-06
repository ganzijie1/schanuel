# The first odd transition block

## 1. Relation classes entering at order `3B`

Assume `L>=3` and put `B=2L+1`.  Before order `3B`, note 91 gives six
active relation chains:

```text
four Q first-layer chains,
two Q^2 second-layer chains.                     (1.1)
```

At order `3B`, two further kinds of classes begin.

1. Theorem 3.3 of note 56 gives the lower and upper baseline `Q^3`
   polynomial-thickening chains.
2. Theorem 3.1 of note 57 gives the lower and upper `b=1` coupled chains.

The second pair is the actual-row realization of the two Koszul transition
residues `x^2y,xy^2` computed in Theorem 4.1 of note 90.

## 2. Spectral upper bound

Filter the relation complex by grid-intersection order, vertex order, and
Koszul degree.  The first page in relation block three contains:

```text
six inherited classes,                            (2.1)
two new chart-thickening classes,                 (2.2)
two odd transition residues.                     (2.3)
```

There is no further class:

- cyclic chart homology gives only (2.2), by note 73;
- the first grid intersection is already resolved by note 91;
- the first nonidentity gauge symbol has precisely the residue (2.3), by
  notes 89--90;
- higher homogeneous pieces of the transition raise the boundary
  filtration beyond this block;
- Cech `H^1` and extra vertex homology vanish by notes 74 and 64.

Convergence of the finite spectral sequence therefore bounds the active
relation quotient at every order `3B<=q<4B` by ten.

## 3. Exact rank theorem

### THEOREM 3.1 -- TEN-STATE BLOCK

For `L>=3` and every `3B<=T<=4B` before source saturation,

```text
dim Rel_L(T)=10B+10(T-3B),                       (3.1)
rank J_L(T)
 =sum_(q<T)(B+2q)-10B-10(T-3B).                (3.2)
```

### Proof

At `T=3B`, Theorems 4.1 of notes 88 and 91 give

```text
dim Rel_L(3B)=4B+6B=10B.                         (3.3)
```

Section 2 gives an increase of at most ten at each subsequent radial
order.  The six inherited chains in (1.1), the two actual baseline chains
from note 56, and the two actual coupling chains from note 57 give ten
relations.  Their highest symbols occupy the five lowest and five highest
angular positions: the transition residues supply exactly the two weights
not present in the layerwise chains.  Hence they are independent modulo
lower radial orders.  The upper and lower bounds agree, proving (3.1), and
row counting gives (3.2).

### COROLLARY 3.2 -- CENTRAL INTERVAL FOR `r=3`

At every unsaturated order `3B<=q<4B`, the coefficient image is exactly

```text
span {ell_(q,n): -L-q+5<=n<=L+q-5}.              (3.4)
```

### Proof

The central inclusion is note 84.  Its codimension is ten, equal to
Theorem 3.1.

## 4. Remaining periodic step

Blocks `r=0,1,2,3` are now exact.  The next block should add only the two
baseline chart chains, raising the active deficit from ten to twelve.  The
next genuinely new transition residue occurs at block five and is governed
by the next primitive odd-tail component after eliminating iterates of
`D_1`.  The full task is `KOSZUL-VERONESE-TRANSITION` from note 89.
