# A missing Katz character preserves the Bockstein residual only equivariantly

## Status

`THEOREM` for a defect-one matrix over a DVR and for a genuinely equivariant
cyclic decomposition.  `EXACT CERTIFICATE` for the missing parity Fourier
mode of the level-five `p=41` residual.  `OBSTRUCTION`: the present truncated
Katz--Bockstein packet is not a `C_20`-equivariant complex, and neither the
circuit second fundamental form nor the vertical-sheet involution supplies
the missing weight character without additional structure.

## 1. The defect-one border criterion

Let `O` be a DVR with uniformizer `pi` and residue field `k`.  Let

\[
 B:O^N\longrightarrow O^N
\]

have

\[
 \operatorname{rank}_k\bar B=N-1,
 \qquad v_\pi(\det B)=1.                                      \tag{1.1}
\]

Choose nonzero left and right kernel vectors

\[
 \ell\bar B=0,\qquad \bar B r=0.                               \tag{1.2}
\]

For a column `F in O^N`, let `J(F)` be the ideal of the `N` by `N`
maximal minors of the bordered matrix `[B F]`.

### THEOREM 1.1 (residual-preserving border)

\[
 \boxed{
 J(F)=(\pi)\ \Longleftrightarrow\ \ell\bar F=0,
 \qquad
 J(F)=O\ \Longleftrightarrow\ \ell\bar F\ne0 .}               \tag{1.3}
\]

The statement is independent of the chosen generator of the left kernel.

Indeed, rank defect one gives

\[
 \operatorname{adj}(\bar B)=u\,r\ell                           \tag{1.4}
\]

for a nonzero `u in k`.  The replacement-column minors, reduced modulo
`pi`, are the coordinates of `adj(B)F`; they all vanish precisely when
`ell F=0`.  If one is nonzero, the bordered Fitting ideal is the unit ideal.
If all vanish, every replacement minor is divisible by `pi`, while the old
minor `det B` has valuation exactly one, so the ideal is exactly `(pi)`.

Thus the Bockstein residual is retained by a very special column, not by a
generic primitive border.  This is the local matrix form of the quotient
condition in Note 491.

## 2. What a missing character would prove

Assume `t` is invertible in `k`, pass if necessary to a finite etale
extension containing `mu_t`, and put `G=C_t`.  For a `G`-module `V`, write

\[
 V=\bigoplus_{\chi\in\widehat G}V_\chi.                         \tag{2.1}
\]

For `ell in V^*`, define its detected support by

\[
 S(\ell)=\{\chi:\ell|_{V_\chi}\ne0\}.                          \tag{2.2}
\]

### THEOREM 2.1 (character protection)

In the setting of Theorem 1.1, suppose the target of `bar B` is `V`.  If

\[
 \bar F\in\bigoplus_{\chi\notin S(\ell)}V_\chi,                 \tag{2.3}
\]

then `[B F]` retains the residual ideal `(pi)`.  If `bar F` has a component
in a detected character and its pairing with `ell` is nonzero, the border
destroys the residual.

This is just character orthogonality followed by (1.3), but it states the
exact representation-theoretic target for the framed exponential column.
For the PD logarithmic coordinate

\[
 H=\log_{\rm PD}(1+F),\qquad \mu_{\rm PD}=c\mathbin{\cdot}H,     \tag{2.4}
\]

the conclusion is unchanged only when `G` acts on the multiplicative units
`1+F_i` by PD-compatible algebra automorphisms.  The logarithm is then
functorial and transports that action to the additive coordinates `H_i`.
A bare linear action on the `F_i` is not enough: if `F` has character `chi`,
the higher logarithm terms generally have characters `chi^2,chi^3,...`.
Thus PD logarithm can transport a genuine multiplicative equivariance, but
it neither creates an action nor preserves an arbitrary declared linear
isotypic condition.

There is a useful converse diagnostic.  If `B` itself is `G`-equivariant
and its left kernel is one-dimensional, that kernel is a `G`-character.
Consequently its Fourier support is a single character (with the usual dual
convention), not a mixture of many characters.  A many-character kernel is
therefore evidence that the displayed cyclic indexing is not an action on
the whole defect-one complex.

## 3. The exact `p=41` parity certificate

For `p=41`, the step-six period is `t=20`.  In the level-five vertical
packet of Round 21, the first twenty entries of the left kernel are

\[
 \ell_0=(16,26,37,28,24,7,35,38,23,20,
          26,7,8,23,2,1,3,32,11,3).                             \tag{3.1}
\]

The weight-index parity vector is

\[
 \varepsilon=((-1)^c)_{c=0}^{19}.                               \tag{3.2}
\]

Directly in `F_41`,

\[
 \sum_{c\text{ even}}\ell_c
 =\sum_{c\text{ odd}}\ell_c=21,
 \qquad \ell_0\varepsilon=0.                                  \tag{3.3}
\]

Hence the artificial bordered column

\[
 F_{\rm par}=(\varepsilon,0,0,0,0)^T                            \tag{3.4}
\]

retains the exact residual ideal `(41)`.  This is the concrete meaning of
the missing Fourier character `j=10`, namely `c -> (-1)^c`.

The full condition is nevertheless

\[
 \sum_{c=0}^{19}\ell_cF_c
 +34F_{20}+18F_{21}+38F_{22}+F_{23}=0\pmod {41}.                 \tag{3.5}
\]

Thus a parity statement about the first page protects the residual only if
the four higher-page components vanish or satisfy the compensating relation
in (3.5).  Merely calling a proposed exponential column "odd" is not enough.

There is also an exact weight-space dictionary.  For these rows,

\[
 k_c=48+6c,\qquad {k_c\over2}=24+3c\equiv4+3c\pmod {20}.       \tag{3.6}
\]

Because `3` is a unit modulo `20`, the step-six orbit runs through every
even Teichmuller weight modulo `40`.  Under (3.6), the missing character is

\[
 (-1)^c=(-1)^{k_c/2}.                                           \tag{3.7}
\]

It distinguishes weights `0 mod 4` from weights `2 mod 4`.  Katz's evenness
condition removes the odd Teichmuller weights, but it does not identify these
two even classes.  Thus the Eisenstein measure permits the `j=10` component;
its absence from `ell_0` is not a parity theorem of the measure.

## 4. Why the present packet is not a `C_20` representation

The twenty `h=0` rows are indexed by classes `c mod 20`, so their discrete
Fourier transform is canonical as linear algebra.  But the 24-row truncated
packet has multiplicities

\[
 L_c=2\quad(0\le c<4),\qquad L_c=1\quad(4\le c<20).              \tag{4.1}
\]

Cyclic translation does not preserve (4.1).  It cannot act on the whole
Bockstein packet while respecting its page filtration.  Consistently, the
computed `h=0` part of `ell` has nineteen nonzero Fourier components.  If a
genuine `C_20` action preserved the full defect-one map, uniqueness of the
left kernel would force a single component by the diagnostic after Theorem
2.1.

Katz's measure still explains the index.  Modulo `p`, multiplication of the
test function by `x^6` has period `t`, since

\[
 x^{6t}=x^{3(p-1)}=1\quad\text{on }\mathbf F_p^\times.           \tag{4.2}
\]

This gives a cyclic character decomposition on a complete special-fibre
weight orbit.  It does not automatically extend across an unequal truncated
Hasse staircase, nor does the Gauss--Manin character twist place the framed
exponential-period coefficient in one of its isotypic summands.  To apply
Theorem 2.1 one needs an equal-orbit filtered model and an equivariant
morphism from the exponential residual line into it.

## 5. The second fundamental form is not a quadratic character

The circuit construction gives

\[
 Q=c\mathbin{\cdot}h,
 \qquad \operatorname{in}_2(Q)=dc\mathbin{\cdot}dh.             \tag{5.1}
\]

Here "quadratic" means order two in the local ideal, or membership in
`Sym^2(T_p^*)`.  A quadratic character instead means a one-dimensional
representation of order two.  Neither notion implies the other.

More concretely:

1. the defect-one circuit `W` has not been equipped with a `C_t` action;
2. the cofactor line has no chosen `C_t` linearization;
3. the second fundamental form is functorial under an action if one is
   supplied, but it does not manufacture that action; and
4. `mu_PD=c dot h` is a contraction in the circuit coordinate bundle, not
   a weight-index eigenvector in the Katz packet.

The algebraic gauge splitting of Note 488 reinforces the point.  The scalar
`Q` is a framed local coefficient, not an invariant derived class from which
a Katz character can be read off.

## 6. The vertical-sheet involution is a different `C_2`

The two vertical Tate sheets do carry a genuine involution

\[
 \tau:T_+\longleftrightarrow T_- .                              \tag{6.1}
\]

It splits the column space into sheet-symmetric and sheet-antisymmetric
parts.  The missing Katz character in (3.2), however, is the quotient

\[
 C_{20}\longrightarrow C_2,qquad c\longmapsto(-1)^c,           \tag{6.2}
\]

acting on the weight-row index.  These are independent actions on opposite
sides of the evaluation matrix.  An abstract identification of their two
sign characters is not an equivariant coupling.

The Tate expansion gives a direct counterexample, rather than only a missing
intertwiner.  With the normalization of Note 485,

\[
 \mathcal F_k(u,q)=\sum_{m\geq1}m^{k-1}
 {u^m+q^m u^{-m}\over1-q^m}.
\]

The genuinely sheet-antisymmetric difference is

\[
 D_k=\mathcal F_k(q^{1/2},q)-\mathcal F_k(-q^{1/2},q)
 =4\sum_{\substack{m\geq1\\m\ {m odd}}}
 m^{k-1}{q^{m/2}\over1-q^m}.                                  \tag{6.3}
\]

Put `k=k_c=48+6c` and reduce modulo `41`.  The coefficient of `q^(1/2)`
in (6.3) is `4` for every `c`, so the sheet-antisymmetric sector already
contains the weight character `j=0`.  It also contains `j=10`: since

\[
 9^6=-1\pmod {41},                                               \tag{6.4}
\]

the `j=10` Fourier transform of (6.3) has coefficient

\[
 [q^{9/2}]\sum_{c=0}^{19}(-1)^cD_{k_c}
 =20\mathbin\cdot4\mathbin\cdot9^{47}=18\ne0\pmod {41}.       \tag{6.5}
\]

Indeed the possible frequencies contributing to `q^(9/2)` are `m=1,3,9`;
Fourier orthogonality kills the first two because their sixth powers are
`1,32`, while (6.4) retains `m=9`.  Hence sheet anti-symmetry neither forces
the missing weight character nor excludes it.

Abstractly the two commuting actions form `C_20 x C_2`.  Its sheet-negative
space decomposes as the direct sum of **all** twenty weight characters.  For
example the constant weight vector tensored with the sheet difference is
anti-symmetric, but its pairing with the first-page kernel is

\[
 \sum_{c=0}^{19}\ell_c=1\ne0\pmod {41}.                         \tag{6.6}
\]

This is an explicit counterexample to the implication "two-sheet
anti-symmetric implies `ell^T F=0`" even on the complete `h=0` orbit.  For
the actual 24-row staircase the implication is still weaker, because the
four higher-page terms in (3.5) remain after any statement about the first
twenty Fourier coordinates.

Such an identification would require a correspondence `J` satisfying an
intertwining relation between weight translation and sheet exchange, plus
stability and linearization of the chosen circuit under that correspondence.
No such `J` is present in Notes 440, 485, or 487.  Therefore neither the
vertical involution nor the circuit Hessian currently puts `mu_PD` into the
missing character.

## 7. The precise equivariant target

The character route can retain, rather than erase, the `p=41` Bockstein
residual only after constructing all of the following:

1. a complete filtered Katz packet carrying an honest `C_t` action;
2. a nonsplit integral theta--residual differential equivariant for that
   action;
3. a `C_t` action on the multiplicative residual units compatible with the
   PD envelope, together with a linearization of the circuit quotient line;
4. proof that the resulting residual column lies in an isotypic summand
   absent from the left-kernel pairing on every Bockstein page; and
5. compatibility of this decomposition with source saturation and
   Frobenius/Cartier normalization.

Under these hypotheses Theorem 2.1 proves preservation of the residual
Fitting factor.  The existing missing parity coefficient proves only that
this mechanism is arithmetically possible at one finite packet; it does not
yet provide the geometric group action or the exponential-period morphism.
