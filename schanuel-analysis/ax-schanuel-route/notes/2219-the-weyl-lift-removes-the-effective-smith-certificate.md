# Note 2219. The Weyl lift removes the effective Smith certificate

> **Status correction (Note 2223).**  The Weyl identity below is correct
> as a formal jet identity, but its claimed application to an algebraic
> interpolation matrix is invalid when \(S\) is a logarithmic period.
> The chart \(y=S+u\) itself has transcendental center.  Algebraic row and
> column operations cannot isolate the nonconstant block \(Z(S)\) inside
> a number-field matrix.  Sections 3--4 must not be used to claim BPP.

## 1. Multiplication by the period is a rational jet operation

For a polynomial \(p(y)\), put

\[
 J_S(p)_i=[u^i]p(S+u),\qquad i\ge0,
\]

and set \(J_S(p)_{-1}=0\).  Multiplication by the global coordinate
\(y\) gives the exact identity

\[
 \boxed{
 S J_S(p)_i=J_S(yp)_i-J_S(p)_{i-1}.}                \tag{1.1}
\]

Thus multiplication by the transcendental center value \(S\) never has
to be used as a scalar row or column operation.  On the coefficient
packet it is the rational Weyl operator

\[
 \mathsf S=\mathsf C-\mathsf R,                     \tag{1.2}
\]

where \(\mathsf C:p\mapsto yp\) raises the column degree and
\((\mathsf Rf)_i=f_{i-1}\) lowers the row index.  The two operators act
on different sides and commute.  Hence every polynomial in \(S\) has a
complete-support rational lift by the binomial expansion of
\((\mathsf C-\mathsf R)^d\).

## 2. The binomial packet is rationally centered

The square block

\[
 B_0(S)_{i,j}=[u^i](S+u)^j,qquad0\le i,j<m,
\]

is the divided-power translation matrix.  Its inverse is translation by
\(-S\), equivalently the change from \(y^j\) to \((y-S)^j\).  Using
(1.2), this change is implemented by rational row/column shifts on the
complete Ferrers packet.  It is unitriangular and has determinant one.

Its largest column increase is \(m-1\).  Starting with the first \(m\)
columns, the available double-width interval \(0\le j<2m\) therefore
contains the whole centered change.  Row lowering never exits the
Ferrers interval \(0\le i<m\).  No additional row or column buffer is
needed.

After centering, the binomial packet is \([I_m\ 0]\).

## 3. Direct exterior realization of the beta block

Every entry of the cleared beta matrix is affine in \(S\):

\[
 Z_{i,j}(S)=D_{n+m-1+j}(A_{n+i+j}S+B_{n+i+j}).       \tag{3.1}
\]

Starting from \([I_m\ 0]\), use (1.1) once for the \(S\)-part of
each coefficient in (3.1).  This gives a rational, complete-support,
two-sided jet operator whose resulting \(m\times2m\) block is exactly
\(Z(S)\).  It uses the beta Pluecker vector directly; it does not choose
a Bezout identity or a square Smith completion.

This distinction matters.  Small-order calculations show that every
maximal minor of \(Z\) has degree exactly \(m\); no single constant minor
exists.  Although two adjacent minors are already coprime in the tested
orders, their naive extended-Euclidean certificates have quadratic-scale
height.  Equation (1.1) avoids paying that artificial certificate height.

The all-place size of the lifted exterior packet is therefore the size
of the beta Pluecker vector itself.  Its Archimedean norm is controlled
by Note 2212, and its finite determinant-line content divides \(2^m\) by
Notes 2204, 2210, and 2211.  There is no additional Smith-transition
ledger.

## 4. Revised remaining BPP gate

Formally, Notes 2218--2219 remove EBSL over \(\mathbf Q[S]\).  They do
not descend that equivalence to the number field of the interpolation
matrix.  What would remain at the formal level is the labelled direct-sum
placement:

1. apply the centering and Weyl shifts independently inside each
   weighted-simplex beta packet;
2. keep the reference center label and all transverse jet indices fixed;
3. place the \(r+1\) theta boundary covectors in the separate direct-sum
   layer of Note 2194, so the row-lowering operator never acts on them;
4. verify that the resulting global operator is block lower triangular
   with identity on the labelled interpolation complement.

This is now a finite index identity.  No Bezout height, new prime
estimate, or new collision theorem remains in this gate.  Until that
labelled block identity is written, BPP and the Schanuel conclusion remain
conditional.

## 5. Verification

Run

```text
python tools/check-note2219-weyl-beta-lift.py
```

The checker verifies (1.1), its iterates, unitriangular centering within
double width, and exact affine beta entries in representative orders.
