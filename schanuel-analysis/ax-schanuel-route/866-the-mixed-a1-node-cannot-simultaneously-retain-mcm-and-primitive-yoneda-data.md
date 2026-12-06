# The mixed `A_1` node cannot simultaneously retain MCM and primitive Yoneda data

## Status

- **THEOREM:** the mixed node `s^2-a mu=0` carries the nontrivial rank-one
  MCM class of the quadratic cone.
- **NO-GO:** restriction to the circuit section `s=0` splits it into the
  independent `a` and `mu` blocks.  Conversely, inserting a unit entry to
  obtain a primitive cyclic Yoneda transmitter makes the presentation
  equivalent to `diag(1,a mu-s^2)` and kills the nontrivial MCM class.
- **CONSEQUENCE:** the ordinary `A_1` vanishing cycle is not by itself the
  missing Airy--residual extension.  A useful carrier needs additional
  filtration/monodromy data not visible in the underlying coherent matrix
  factorization.

## 1. The mixed node and its MCM class

Let

\[
 Q=k[[a,\mu,s]],
 \qquad f=s^2-a\mu,
 \qquad R=Q/(f).
\]

Define

\[
 M=\begin{pmatrix}s&a\\ \mu&s\end{pmatrix},
 \qquad
 N=\begin{pmatrix}s&-a\\-\mu&s\end{pmatrix}.              \tag{1.1}
\]

Then

\[
 MN=NM=fI_2.                                               \tag{1.2}
\]

Thus `coker(M)` is the odd rank-one MCM module of the `A_1` cone, equivalent
to the nonprincipal reflexive ideal `(s,a)`.  This is the same parity class
as the Veronese matrix factorization in Note 63 after renaming coordinates.
Unlike the ramified smooth divisors of Note 865, the total hypersurface has
an isolated singularity at `(a,mu,s)=0`.

## 2. Circuit restriction splits the class

The natural return to the two circuit parameters sets `s=0`.  Then

\[
 M|_{s=0}=\begin{pmatrix}0&a\\ \mu&0\end{pmatrix}.         \tag{2.1}
\]

Exchanging its two columns gives

\[
 \operatorname {diag}(a,\mu).                              \tag{2.2}
\]

Hence the restricted cokernel is

\[
 R/(a)\oplus R/(\mu).                                     \tag{2.3}
\]

It has determinant `a mu`, but its first Fitting ideal is `(a,mu)`.  The
vertical Airy/theta divisor and horizontal exponential residual are split;
there is no primitive upper-right Yoneda entry joining them.

## 3. A unit entry trivializes the matrix-factorization class

The desired cyclic transmitter has the schematic presentation

\[
 U=\begin{pmatrix}a&1\\s^2&\mu\end{pmatrix},
 \qquad\det U=a\mu-s^2.                                   \tag{3.1}
\]

Because `U` contains a unit entry, elementary row and column operations over
`Q` give

\[
 U\sim\operatorname {diag}(1,a\mu-s^2).                   \tag{3.2}
\]

Therefore its cokernel is just the hypersurface structure module
`Q/(a mu-s^2)`; it does not represent the nontrivial odd MCM class.

More generally, any `2 by 2` presentation with a unit entry is equivalent
to `diag(1,det U)`.  Thus, in rank two, the conditions

\[
 \text{nontrivial minimal MCM factorization}
 \quad\text{and}\quad
 \operatorname {Fitt}_1(U)=Q                              \tag{3.3}
\]

are mutually exclusive.

## 4. Meaning for the exceptional-intersection route

The mixed node supplies two independent geometric directions and a genuine
vanishing-cycle class, but its coherent restriction forgets the nonsplit
link precisely where the circuit comparison is needed.  The primitive
Yoneda block supplies the desired link, but as an underlying coherent
presentation it is geometrically trivial.

Consequently the missing object cannot be only a coherent MCM module on a
quadratic degeneration.  It must retain an extra filtered Frobenius,
connection, perverse, or vanishing-cycle extension whose specialization is
strict on the Yoneda filtration even though the underlying coherent module
splits as in (2.3).  This restates the remaining task in genuinely geometric
terms without counting the node discriminant as residual gain.

