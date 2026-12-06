# The primitive wedge has a closed unit-pivot ladder

Exact elimination reveals a direct route to unimodularity which avoids the
large Schur-core determinant identity of Note 1222.  Every pivot is `+1` or
`-1`, and its row has a closed Ferrers formula.

## 1. Notation

Put

\[
                         m=s-3.                     \tag{1}
\]

Order columns `(delta,beta,P,x)` by increasing `P`, then increasing `beta`,
then increasing `x`, and finally `delta=0,1`.  Here

\[
                         0\le x\le m-P.             \tag{2}
\]

At each step, pivot on the row specified below and take the exact Schur
complement.  All row coordinates refer to the original Ferrers labels;
previously used rows and columns have already been removed.

## 2. The `P=0` face

For `beta=0`, use

\[
 (\varepsilon,\eta,p,x_r)=
 \left(\delta,0,(m-x)\bmod2,
       \left\lfloor{m-x\over2}\right\rfloor\right). \tag{3}
\]

For `beta=1` and `x<m`, use

\[
 (\varepsilon,\eta,p,x_r)=
 \left(\delta,0,(m+x+1)\bmod2,
       \left\lfloor{m+x+1\over2}\right\rfloor\right). \tag{4}
\]

At the last endpoint `beta=1,x=m`, use

\[
                         (\delta,1,0,m).             \tag{5}
\]

Every pivot on this face is `+1`.

## 3. The `P=1` face

Put `ell=m-1`.  For `beta=0`, use

\[
 (\delta,1,(\ell-x)\bmod2,
  \lfloor(\ell-x)/2\rfloor),                       \tag{6}
\]

with pivot

\[
                         (-1)^{\ell+x+1}.            \tag{7}
\]

For `beta=1`, use

\[
 (\delta,1,(\ell+x+1)\bmod2,
  \lfloor(\ell+x+1)/2\rfloor),                     \tag{8}
\]

with pivot

\[
                         (-1)^{\ell+x}.              \tag{9}
\]

For each `delta,x`, exactly one of (7) and (9) is negative.  Hence there
are `2(s-3)` negative pivots in total, an even number.

## 4. All faces `P>=2`

Put `ell=m-P`.  For `beta=0`, use

\[
 (\delta,(\ell-x)\bmod2,P,
  \lfloor(\ell-x)/2\rfloor).                       \tag{10}
\]

For `beta=1`, use

\[
 (\delta,(\ell+x+1)\bmod2,P,
  \lfloor(\ell+x+1)/2\rfloor).                     \tag{11}
\]

Every pivot in (10)--(11) is `+1`.

The rows (3)--(6), (8), (10)--(11) form a partition of all four copies of
`Delta_s`; thus the ladder terminates at the empty matrix.

## 5. Determinant consequence

The pivot product is one.  The sign of the row and column permutations in
this closed ladder is

\[
                         (-1)^{\lfloor(s-1)/2\rfloor}. \tag{12}
\]

Therefore, once the pivot formulas are proved under Schur updating,

\[
                         \det U_s=(-1)^{\lfloor(s-1)/2\rfloor}. \tag{13}
\]

This would finish the primitive wedge theorem directly.

## 6. Exact status

The closed ladder, including every intermediate Schur complement, is
verified in exact integer arithmetic for `3<=s<=10`.  It is stronger than
checking the final determinant: every one of up to 144 prescribed pivots is
individually checked to equal its closed signed value.

The remaining all-order proof is now a local elimination identity:

> Assuming all earlier pivots in the order above, the updated entry at the
> prescribed row and column is (7), (9), or `+1`.

Because each update uses a unit pivot, this can be attacked by Pascal's
identity without any denominator or nonvanishing circularity.

Run

```text
python tools/check-primitive-wedge-unit-pivot-ladder.py 3 4 5 6 7 8 9 10
```

to reproduce the exact audit.
