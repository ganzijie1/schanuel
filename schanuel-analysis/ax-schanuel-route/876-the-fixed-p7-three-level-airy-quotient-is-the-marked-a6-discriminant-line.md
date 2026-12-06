# The fixed `p=7` three-level Airy quotient is the marked `A_6` discriminant line

## Status

- **THEOREM:** at `p=7,a=0`, the three-level minimal Airy Frobenius quotient
  and the `A_6` Cartan discriminant quotient are isomorphic as integral
  `O`-lines.
- **THEOREM:** the Cartan endpoint and the primitive marked Airy return agree
  after one unit rescaling.
- **POSITIVE ADVANCE:** the fixed-fibre filtered quotient comparison required
  by Note 873 is explicit; the remaining problem is its strict extension in
  the parameter/residual family and its adelic algebraization.

## 1. Canonical Cartan discriminant functional

Let `C=C_6` and put

\[
 w=(1,2,3,4,5,6)^t.
\]

A direct calculation gives

\[
 Cw=7e_6.                                                  \tag{1.1}
\]

Since `C` is symmetric, the functional

\[
 \lambda_C:O^6\longrightarrow O/(7),
 \qquad v\longmapsto w^tv\pmod7                          \tag{1.2}
\]

annihilates `im C`.  It induces

\[
 \overline\lambda_C:\operatorname {coker}C
 \xrightarrow{\sim}O/(7),                                \tag{1.3}
\]

because both sides have length six over the `pi`-DVR `O`, and

\[
 \overline\lambda_C([e_1])=1.                            \tag{1.4}
\]

Thus the first endpoint is a canonical primitive generator of the Cartan
discriminant line.

## 2. Three-level Airy ideal

Let `g` be the minimal-slope scalar of the fixed-fibre inverse Airy
Frobenius.  Note 860 proves

\[
 g=\pi^2u,
 \qquad u\in O^\times.                                    \tag{2.1}
\]

For the three consecutive semilinear levels put

\[
 g_{[3]}=\sigma^2(g)\sigma(g)g.                           \tag{2.2}
\]

The coefficient Frobenius preserves the uniformizer valuation, hence

\[
 g_{[3]}=\pi^6u_3=7u_3',
 \qquad u_3,u_3'\in O^\times.                             \tag{2.3}
\]

Therefore

\[
 O/(g_{[3]})\simeq O/(7).                                 \tag{2.4}
\]

Multiplication by `(u_3')^(-1)` gives a strict integral isomorphism between
the two quotient ideals.

## 3. Marked endpoint compatibility

The normalized one-level return is

\[
 \rho=\frac{c_2}{g}\equiv\frac12\pmod\pi,                \tag{3.1}
\]

so `rho` is a unit.  Scaling the Cartan marked endpoint by `rho` (or scaling
the quotient trivialization by `rho^(-1)`) sends

\[
 [e_1]\longmapsto[\rho]                                   \tag{3.2}
\]

in the Airy quotient.  Unit scaling preserves the Cartan lattice, the unit
complementary minor, and every Fitting ideal.

Consequently the fixed-fibre data

\[
 (\operatorname {coker}C_6,[e_1])
 \quad\text{and}\quad
 (O/(g_{[3]}),[\rho])                                     \tag{3.3}
\]

are strictly isomorphic as marked integral quotient lines.

## 4. Scope and remaining family theorem

Equation (3.3) closes the local invariant comparison at one pinned good
fibre.  It does not yet construct a morphism of the full rank-three marked
Dwork connection to a family of `A_6` vanishing-cycle complexes.

The required extension theorem must show that, on one algebraic/overconvergent
parameter neighbourhood:

1. the quotient isomorphism (3.3) varies by bounded integral gauges;
2. the endpoint class remains the actual marked return class, not merely a
   chosen unit generator;
3. the final plumbing coordinate is the algebraic Padé residual row; and
4. the resulting family descends to the common adelic ring with the quotient
   metric of Note 875.

Local horizontalization from Note 808 suggests clauses 1--2 analytically;
clauses 3--4 are the unresolved same-period algebraization.

