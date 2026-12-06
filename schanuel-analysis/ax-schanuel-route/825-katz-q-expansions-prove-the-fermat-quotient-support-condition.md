# Katz q-expansions prove the Fermat-quotient support condition

## Status

- **THEOREM:** for every odd (p\ge5\), a suitable single-variable Katz
  Eisenstein measure has nonzero mod-(p\) mass on an even clopen subset of
  \(\mathbf Z_p^\times\) where (q_p\) is a unit.
- **THEOREM:** after a fixed algebraic weight twist, all restricted moments
  \(q_p^N\) are primitive for every (N\).
- **CONSEQUENCE:** the theta side of Note 824 supplies a genuine coherent
  (mathcal O/p^N\) first layer; the support condition is no longer open.
- **OPEN:** push this Iwasawa Bockstein extension through the marked Airy
  specialization-sensitive Ext correspondence.

## 1. Katz interpolation with a locally constant test function

Let (\mu^{(a)}\) be Katz's single-variable Eisenstein measure. For an even
locally constant function (f\) and an even integer (k\ge2\), its
interpolation formula is

\[
 \mu^{(a)}(z^{k-1}f)=(1-a^k),2G_{k,f},             \tag{1.1}
\]

where the positive Fourier coefficients of (2G_{k,f}\) are

\[
 [q^n],2G_{k,f}
 =2\sum_{d\mid n}d^{k-1}f(d).                     \tag{1.2}
\]

Choose (a\bmod p\) of order (>2\) and take (k=2\), so (1-a^2\) is a
unit modulo (p\).

## 2. A non-Teichmüller disk with unit mass

Choose a residue (r\bmod p^2\) such that

\[
 q_p(r)\not\equiv0\pmod p,
 \qquad r\not\equiv\pm1\pmod{p^2}.
\]

Let (U\) be the union of the two disks (r+p^2\mathbf Z_p\) and
(-r+p^2\mathbf Z_p\), and let (f=1_U\). It is even. Dirichlet's theorem
gives a rational prime (\ell\equiv r\pmod{p^2}\). Since (1\notin U\), the
only divisors of (\ell\) contribute

\[
 [q^\ell],2G_{2,f}=2\ell.                         \tag{2.1}
\]

This is a (p\)-adic unit. Multiplying by (1-a^2\) preserves that property,
so the modular form

\[
 \nu(U):=\mu^{(a)}(z f)
\]

is nonzero modulo (p\). Here (\nu\) is the fixed weight-twist of the Katz
measure by the unit-valued function (z\).

## 3. Primitive moments at every level

Because (q_p(-u)=q_p(u)\) for odd (p\), (q_p\bmod p\) has the same
nonzero constant value (c\) on both components of (U\). Hence

\[
 \int_Uq_p(u)^N\,d\nu
 \equiv c^N\nu(U)\not\equiv0\pmod p              \tag{3.1}
\]

for every (N\ge0\). Combined with Note 824, this proves that the final
associated-graded quotient of the raw/divided Katz tower is
(\mathcal O/p^N\) and remains primitive under measure evaluation.

The construction uses one fixed clopen restriction and one fixed weight
twist; it is compatible with every Bockstein level (N\).

## 4. Remaining interface

The theta/Iwasawa side now has the exact coherent first layer required by the
filtered cyclic module. The unresolved map is no longer a theta support or
higher-Bockstein problem. It is precisely the specialization-sensitive
pullback/pushout from this Katz extension class to the marked Airy Ext class,
together with its complex residual coefficient.

