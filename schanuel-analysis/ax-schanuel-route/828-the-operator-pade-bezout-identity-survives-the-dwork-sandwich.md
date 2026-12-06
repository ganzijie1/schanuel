# The operator Padé--Bézout identity survives the Dwork sandwich

## Status

- **THEOREM:** the adjacent Padé identity holds for every endomorphism (S\),
  and remains exact after arbitrary left/right linear maps.
- **CONSEQUENCE:** one need not prove that the Dwork projector preserves a
  two-column Plücker coordinate. A bordered operator construction reduces the
  comparison to the single moment (\ell\psi S^{2n-1}i\).
- **REDUCTION:** the remaining algebraization gate is a primitive nonvanishing
  and linear-height estimate for that sandwiched moment.
- **OPEN:** prove this estimate in the marked cubic Dwork complex.

## 1. Endomorphism identity

Let (V\) be a module over a commutative ring and (S\in\operatorname{End}(V)\).
Because the scalar Padé identity is a polynomial identity, substitution gives

\[
 P_n(S)P_{n-1}(-S)-P_n(-S)P_{n-1}(S)
 =2(-1)^{n+1}S^{2n-1}.                            \tag{1.1}
\]

No commutation with another operator is required; all four Padé factors are
polynomials in the same (S\).

Let (i:W\to V\), (\psi:V\to V'\), and (\ell:V'\to L\) be arbitrary linear
maps. Sandwiching (1.1) gives

\[
\ell\psi\!left(
P_n(S)P_{n-1}(-S)-P_n(-S)P_{n-1}(S)
\right)i
=2(-1)^{n+1}\ell\psi S^{2n-1}i.                 \tag{1.2}
\]

Thus the semilinear Dwork projection and marked return may be applied *after*
forming the adjacent cross numerator. They cannot create a Cauchy--Binet
cancellation among separate projected minors.

## 2. Correct bordered construction

The algebraic finite-level object should retain the four composed operator
paths in the left side of (1.2), rather than first replacing each path by its
scalar returned value and then taking a (2\times2\) determinant. The former
has exact numerator (1.2); the latter generally does not.

For the cubic splitting exponent

\[
S=\pi_p(z^3+az-z^{3p}-a^pz^p),
\]

the remaining scalar is

\[
M_n=\ell\psi S^{2n-1}i.                             \tag{2.1}
\]

A proof that (M_n\) is nonzero with only fixed content and
(h(M_n)=O(n)\) would supply the common algebraic coefficient required in
Note 826.

## 3. Limitation

Finite Padé polynomials do not individually define exact Dwork cochain maps;
the chain identity belongs to the full exponential multiplier. Therefore the
bordered complex must record the truncation error as a separate homotopy row.
Equation (1.2) eliminates determinant cancellation but does not by itself
prove that the error row is smaller than the Airy second slope.

