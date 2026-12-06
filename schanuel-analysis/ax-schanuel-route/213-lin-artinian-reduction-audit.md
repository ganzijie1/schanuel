# Lin's Artinian reduction: proof anatomy and transfer to the missing edge

## 1. Bibliographic correction

Yuxin Lin, *Artinian reduction applied to the Largest Intersection Problem*,
arXiv:2611.01273v1 (31 October 2026), is not a paper on Grothendieck's period
conjecture.  The period paper previously intended in this project is analyzed
in note 201.

Lin studies the following finite-intersection problem.  If an `r`-dimensional
space of degree-`d` forms in `P^m` has zero-dimensional common zero locus, how
large can that locus be?  The new result proves the conjectured exact formula
in the range

```text
binom(m+d,d)-binom(d+2,2) < r <= binom(m+d,d).
```

The result is characteristic-free over an algebraically closed field.  It
extends the previously known terminal range
`binom(m+d,d)-d <= r` and the complete solution for `m=2`.

## 2. The exact reduction

For a zero-dimensional scheme `Gamma`, choose a linear form `ell` avoiding its
support and set

```text
A(Gamma)=S(Gamma)/(ell).
```

Since `ell` is a non-zero-divisor, the exact sequence for multiplication by
`ell` gives

```text
dim A(Gamma)                 = deg Gamma,
dim A(Gamma)_{<=d}           = h_{S(Gamma)}(d),
dim A(Gamma)_{>=d+1}=g_A(d)  = h^1(P^m,I_Gamma(d)).
```

Thus failure to impose independent degree-`d` conditions is exactly the tail
of a finite graded algebra.  If `Gamma` lies in a complete intersection of `m`
degree-`d` hypersurfaces, the defining ideal of `A(Gamma)` contains a regular
sequence of degrees `(d,...,d)`.

The central algebra theorem is:

```text
dim A <= td+d-t+1,  2<=t<=d
        =>
g_A(d) <= binom(t-1,2),
```

for every standard graded Artin quotient whose ideal contains such a regular
sequence.  The cases `dim A<=3d-1` and `dim A<=d^2+2` receive sharper endpoint
forms.

## 3. How the proof works

### 3.1 Gorenstein reduction for the zero-tail criterion

Every standard graded Artin algebra has a graded Gorenstein quotient with the
same socle degree.  Perfect pairing makes its Hilbert function symmetric.
Macaulay growth then forces a long Hilbert function whenever the socle degree
exceeds `d`.  Under the length bound `3d-1`, the only possible small embedding
dimension obstructions are quotients supported on a line or a planar conic.

This yields an exact criterion: `g_A(d)=0` iff every graded quotient `B` obeys

```text
h_B(1)<=1                    => dim B<=d+1,
h_B(1)=2 and h_B(2)<=2       => dim B<=2d+1.
```

The regular sequence improves these bounds to `d` and `2d`, ruling out both
obstructions.

### 3.2 Strict Macaulay descent

Ordinary Macaulay growth gives `h(i+1)<=h(i)^{<i>}`.  Lin combines it with
Gotzmann persistence and the contained regular sequence to make the inequality
strict in the tail: for `i>=d-1`, equality would persist forever in an Artin
quotient, a contradiction.  In particular,

```text
0<h_A(i)<=i  =>  h_A(i+1)<h_A(i).
```

This converts one tail value into a triangular bound for the whole tail.

### 3.3 Hyperplane recursion

For a nonzero linear form `ell`, define

```text
C=A/ell A,
B=A/Ann_A(ell),       so (ell A)(1) is isomorphic to B.
```

Then the two exact ledgers are

```text
dim A = dim B + dim C,
g_A(d)=g_B(d-1)+g_C(d).
```

Strong induction on `dim A`, a lower bound for the prefix of `B`, and a
seven-case analysis according to the length of `C` close the sharp triangular
bound.  The last case is especially useful: if every hyperplane quotient is
too short, multiplication by every nonzero linear form is surjective in the
tail; two independent multiplication matrices would otherwise give an
everywhere-invertible pencil.  Over an algebraically closed field its
determinant has a root, so the Hilbert function must strictly decrease.

## 4. What transfers to our missing-edge problem

The paper supplies a rigorous replacement for the unsupported implication

```text
local exactness + duality shift => global filtered exactness.
```

The correct route is to construct the residual terminal obstruction as the
tail of an actual standard graded Artin quotient `R_L`.  Then one may try to
prove:

```text
(A) R_L is a quotient of the asymmetric checkerboard/frequency algebra;
(B) its ideal contains an explicit homogeneous regular sequence;
(C) its total length lies in Lin's sharp range;
(D) every embedding-dimension-one or conic-type quotient is excluded by
    first-block unisolvence (note 210).
```

If `(A)--(D)` hold, Lin's Theorem 3.1 forces the residual tail to vanish and
closes precisely the Rees--Cech gluing gap identified in note 212.  This would
avoid asserting an unconstructed global chain equivalence.

## 5. Present boundary

Note 214 now proves a stronger negative statement about `(A)`: the natural
pre-crossing row space is not stable under any of the four truncated source
multiplications.  For `2<=L<=5`, adjoining the pullback by any one generator
fills the entire residual quotient; the failure is maximal.  The exact
commutator formula shows that this failure is supported on the corresponding
top edge.

Therefore Lin's theorem does not directly prove missing-edge saturation.  A
relative version would have to retain the boundary defect module, and
surjectivity of that defect is dual to the original one-edge observability
target.  The viable transfer is thus limited to the interior Hilbert ledger;
the edge must still be handled by the Hahn/Jacobi comparison.

The method has no direct transcendence conclusion and proves nothing about
Grothendieck periods, `log 2 log 3`, `pi+e`, or Schanuel without the later
arithmetic stages.
