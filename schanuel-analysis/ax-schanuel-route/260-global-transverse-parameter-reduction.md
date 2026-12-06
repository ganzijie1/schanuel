# Reduction to a controlled global transverse parameter

## 1. The directional jet ideal

Retain the grid ideal `I=(F(s),G(t))` and the constant nonzero derivation
`D=alpha partial_s+beta partial_t`.  Put

```text
I_[U]={P:D^bP in I for 0<=b<=U}.                           (1.1)
```

At every grid point choose linear parameters `x,y` with `D=partial_x` and
`Dy=0`.  Then

```text
(I_[U])_p=(y,x^(U+1)).                                    (1.2)
```

## 2. One-generator reduction

### PROPOSITION 2.1

Suppose `Y_U` satisfies

1. `Y_U in I_[U]`; and
2. at every grid point, the image of `Y_U` in `m_p/m_p^2` is nonzero.

Because `DY_U` vanishes at the point, this nonzero cotangent vector
automatically annihilates `D` and is the transverse covector.

Then

```text
I_[U]=I^(U+1)+(Y_U).                                      (2.1)
```

### Proof

The right side is contained in `I_[U]` by Leibniz.  Localize at a grid
point.  By the formal inverse-function theorem, `Y_U` may be completed to
regular parameters `X,Y_U`.  The local quotient by
`m_p^(U+1)+(Y_U)` has basis

```text
1,X,...,X^U                                               (2.2)
```

and hence length `U+1`.  It is contained in `(I_[U])_p`, whose quotient
has the same basis and the same length by (1.2); therefore the two local
ideals agree.  Away from the grid both are the unit ideal. `square`

For `U=1`, the discrete Wronskian of note 259 is such a `Y_1`.

## 3. Existence versus quantitative existence

An abstract `Y_U` always exists.  Prescribe at each grid point the truncated
jet of a local transverse parameter and use the Chinese remainder theorem
for the pairwise comaximal ideals `m_p^(U+1)`.  The resulting polynomial
has the required directional derivatives and transverse linear part.

This observation does not prove the desired interpolation theorem.  A
naive Chinese-remainder lift may have degree and arithmetic height on the
scale of the total number `n^2` of points.  What notes 256--257 require is
a structured lift with radial degree near

```text
(U+1)n                                                    (3.1)
```

and divided-power height linear in the grid parameters.

Note 261 resolves the geometric degree part by a separated univariate
Hermite root retraction: it constructs such a `Y_U` with degree strictly
below `(U+1)n`.  The remaining issues are rectangle division and integral
height, not geometric existence.

## 4. Reformulated constructive target

### TARGET 4.1 -- CONTROLLED TRANSVERSE PARAMETER

Construct `Y_U` satisfying Proposition 2.1 such that:

1. its Newton support lies in a union of `U+2` staircase blocks whose
   radial width is at most `(U+1)n`;
2. the transition matrices between frame charts are unitriangular after
   localizing only the frame determinant and fixed Hasse primes; and
3. the primitive coefficient height is `O(U n log n)` before tensoring
   with the global section packet.

Together with division by `I^(U+1)+(Y_U)`, such a construction would give
the directional-Hermite right inverse sought in Target 2.1 of note 257.

## 5. Recursive construction problem

Starting with

```text
Y_1=beta G'F-alpha F'G,                                   (5.1)
```

one may seek

```text
Y_(r+1)=Y_r+C_r,             C_r in I^(r+1),              (5.2)
```

so that `D^(r+1)Y_(r+1)` vanishes modulo `I`.  In the conormal algebra,
the correction equation is a split linear equation because `F'(a)` and
`G'(b)` are units at every grid point.  The unresolved issue is to solve
all these equations in a Newton basis without accumulating the full grid
discriminant at every step.

This is the same arithmetic obstruction as the normalized-minor problem:
the geometric ideal equality is formal, while a low-height integral
splitting is not.
