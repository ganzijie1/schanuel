# Carrier jets have full complex rank

## 1. The carrier-tensored functions

Let

\[
 R=\overline{\mathbb Q}[\lambda,A,B],
 \qquad H=2A^2-AB-q,quad q\ne0,
\]

under the hypothetical rational product relation.  Since

\[
 A(2A-B)=q,
\]

the quotient is

\[
 R/(H)\simeq
 \overline{\mathbb Q}[\lambda,A,A^{-1}],                  \tag{1.1}
\]

and is a domain.

For every \(s\), choose lifts \(u_{s,\alpha}\) of a basis of the degree-
\((m-2s)\) quotient piece, with

\[
 1\le\alpha\le q_{m,s}=(m-2s+1)^2.
\]

For \(s\ge1\), let \(w_s(\lambda)\) be the primitive balanced carrier from
Note 411; put \(w_0=1\).  Define

\[
 F_{s,\alpha}=H^su_{s,\alpha}w_s(\lambda).                \tag{1.2}
\]

## 2. Algebraic independence of the carrier blocks

### THEOREM 2.1

The collection of all \(F_{s,\alpha}\), for
\(0\le s\le\lfloor m/2\rfloor\), is linearly independent over
\(\overline{\mathbb Q}\).  Its cardinality is

\[
 N_m=\sum_sq_{m,s}=\binom{m+3}{3}.                        \tag{2.1}
\]

### Proof

Suppose a linear relation exists, and choose the smallest \(s_0\) whose block
has a nonzero coefficient.  Divide the relation by \(H^{s_0}\) and reduce
modulo \(H\).  This gives

\[
 w_{s_0}(\lambda)
 \sum_\alpha c_\alpha\bar u_{s_0,\alpha}=0
 \quad\text{in }R/(H).                                   \tag{2.2}
\]

The carrier \(w_{s_0}\) is a nonzero polynomial in \(\lambda\), hence a
non-zero-divisor in the domain (1.1).  The classes
\(\bar u_{s_0,\alpha}\) are a basis, so every \(c_\alpha\) is zero, a
contradiction.  The count is the Hilbert identity of Note 399. \(\square\)

The total polynomial degree satisfies

\[
 \deg F_{s,\alpha}
 \le2s+(m-2s)+(2s+3)
 \le2m+3,                                                 \tag{2.3}
\]

because \(\deg w_s\le2s+3\).

## 3. Finite jet injectivity

Let \(\gamma\) be the three-variable logarithmic trajectory of Note 399 through
the target point \(b\).  It is Zariski dense and satisfies the Noetherian
multiplicity estimate

\[
 \operatorname{ord}_b(P\circ\gamma)
 \le(D+a)^3+2(D+a)^2                                     \tag{3.1}
\]

for every nonzero polynomial \(P\) of degree at most \(D\).

Set

\[
 M_m=(2m+3+a)^3+2(2m+3+a)^2.                             \tag{3.2}
\]

### THEOREM 3.1

The truncated jet map

\[
 J_{M_m}:\operatorname{span}\{F_{s,\alpha}\}
 \longrightarrow\mathbb C^{M_m+1},
 \qquad
 P\longmapsto
 \left(\frac{(P\circ\gamma)^{(j)}(b)}{j!}\right)_{j=0}^{M_m}
                                                                    \tag{3.3}
\]

is injective.  Consequently its matrix contains a nonzero
\(N_m\times N_m\) jet minor.

### Proof

If a nonzero \(P\) lay in the kernel, Theorem 2.1 and the Zariski density of
\(\gamma\) would make \(P\circ\gamma\) nonzero, while its order at \(b\) would
exceed \(M_m\).  This contradicts (3.1) and (2.3).  An injective matrix has a
nonzero maximal minor. \(\square\)

Moreover every column in the order-\(s\) block is divisible by
\((H\circ\gamma)^s\).  Since \(H(b)=0\) and \(H'(b)\ne0\), it has forced Taylor
order at least \(s\).  The total forced order remains

\[
 E_m=\sum_ssq_{m,s}=\frac1{48}m^4+O(m^3).                \tag{3.4}
\]

## 4. What rank does not control

**Correction after Note 414.**  The warning below applies to the
one-variable trajectory jet map (3.3).  It is not the jet interface in the
separated-weight interpolation theorem used by the pi argument, whose rows are
multivariable coefficient packets.  Note 414 proves that the balanced carriers
preserve the complete multivariable jet simplex whenever their target values
are nonzero.  Thus Target 4.1 below has been superseded, for that application,
by the all-weight nonvanishing Target 5.1 of Note 414.

Theorem 3.1 closes the complex nonvanishing/rank gate for the carrier-tensored
space.  It does not give the near-optimal pivot profile required by the
determinant estimate.  The crude cutoff is

\[
 M_m=8m^3+O(m^2),
\]

whereas

\[
 N_m=\frac16m^3+O(m^2).
\]

A maximal minor chosen only from injectivity may therefore use Taylor rows much
later than the separated-weight profile and lose the collision saving in row
factorials and Cauchy weights.

### TARGET 4.1 (pivot-energy strictness)

Find a nonzero maximal minor with row set \(J_m\subset[0,M_m]\) satisfying the
same weighted-order bound as the full separated simplex, up to \(O(m^3)\):

\[
 \sum_{j\in J_m}j
 \le \text{optimal separated row energy}+O(m^3).          \tag{4.1}
\]

This is strictly stronger than full rank and strictly weaker than demanding the
first \(N_m\) consecutive jets be invertible.  Together with Note 412 and an
algebraic specialization of the selected sheet, it is the remaining analytic
interpolation input.
