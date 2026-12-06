# The standard Dwork second fundamental form restores a unit Cartier pivot

## Status

- **THEOREM:** the primitive residual coefficient of the Padé connection
  cross-symbol pairs with the marked Airy second fundamental form by the
  scalar `-2/3` at the Padé/Dwork base.
- **NO-GO:** for every Dwork prime `p>=5`, this scalar is a unit.  The
  standard Gauss--Manin completion restores the omitted Cartier pivot and
  produces no Smith gain.
- **CONSEQUENCE:** Target CS-FROB of Note 856 cannot follow from ordinary
  Frobenius horizontality plus the first second-fundamental-form row.  A
  higher nonlinear/derived cross term is necessary.

## 1. The two primitive symbols

Note 856 gives, at the three-channel Padé base,

\[
 [\mu]\Omega_L=2e_0\wedge e_1.                            \tag{1.1}
\]

Here `[mu]` denotes the coefficient of the residual coordinate.  Thus the
primitive two-plane occupied by the residual coefficient is
`span(e_0,e_1)`, and its complementary direction in the marked rank-three
module is `e_2`.

On the other hand, Note 803 computes the second fundamental form of the
monomial Airy complement into the marked boundary line:

\[
 \beta(e_1)=0,
 \qquad \beta(e_2)=-\frac13.                              \tag{1.2}
\]

The factor `1/pi` from reduction and the `pi` from the parameter connection
have already cancelled in (1.2); it is the normalized integral symbol.

## 2. Exact cross-symbol pairing

Complete the primitive exterior coordinate (1.1) by the transverse row
`beta`.  Laplace contraction gives

\[
 \boxed{
 \langle\beta,2e_0\wedge e_1\rangle
 =2\beta(e_2)=-\frac23.}                                  \tag{2.1}
\]

Up to the fixed orientation sign, (2.1) is exactly the bordered determinant
pairing `b_II(v_F)` of Note 445: the truncated block spans the first two
directions, the Frobenius/Cartier kernel is the complementary direction,
and the second-fundamental-form row completes it.

For every prime `p>=5`,

\[
 -2/3\in\mathbb Z_p^\times.                               \tag{2.2}
\]

Therefore the completed matrix has a unit maximal minor.  Its first omitted
Cartier direction is restored integrally, and no positive Smith valuation
survives primitive saturation.

## 3. Meaning for the residual equation

The unit in (2.2) is good news for complex/nonarchimedean rank: the
connection cross-symbol is genuinely transverse and cannot vanish
identically.  It is bad news for arithmetic amplification.  Modulo `p`, the
standard transverse row detects the missing direction rather than killing
it.

Consequently an identity obtained solely from

\[
 D\Phi=p\Phi D^\sigma
\]

and the first connection matrix can only conjugate or restore this unit
pivot after the Tate factor is removed.  Any apparent factor `p` before
normalization is the ordinary Cartier/Tate comparison factor excluded in
Notes 303--304 and 549.

## 4. Revised target

A viable residual-dependent finite operator must begin beyond the first
second fundamental form.  Its normalized cross pairing must satisfy

\[
 \beta_p^{(r)}\ne0\text{ in characteristic zero},
 \qquad
 v_p(\beta_p^{(r)})>0,                                  \tag{4.1}
\]

after the unit `-2/3` pivot and every Tate factor have been eliminated.
Possible locations are:

1. a higher divided-Frobenius commutator involving the variation of the
   return row, not the first connection matrix;
2. a nonlinear term in `phi(mu)-(1+mu)^p+1` paired with a nontrivial Airy
   Bockstein page; or
3. a genuinely derived differential whose cross pairing is invisible to
   the complete first Cartier box.

Each candidate must be evaluated against the same primitive residual
coefficient (1.1).  A unit pairing merely repeats the no-go above.
