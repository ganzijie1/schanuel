# The first attachment relation is an arm-tail window

Note 1201 reduced the base `v=1` problem to the first relation degree of a
`2s`-generator radial Krylov module.  Directly treating all packets up to that
degree uses order `s^3` columns.  The first relation has a much smaller,
canonical border support.

## 1. Notation

Let

\[
 C_u=(c_{u,1},\ldots,c_{u,2s})
\]

be the source-`u` packet of upper/lower collision residuals modulo the Padé
base `B_s`.  Within a packet use the arm order

\[
 (m=1,+),(m=1,-),\ldots,(m=s,+),(m=s,-).
\]

Put

\[
 L_s=\left\lfloor{2s^2-s+3\over2}\right\rfloor,
 \qquad
 M_s=\left\lfloor{3s-1\over2}\right\rfloor.       \tag{1}
\]

The two floor functions have the parity-free difference

\[
 \boxed{L_s-M_s=s^2-2s+2=(s-1)^2+1}.                \tag{1a}
\]

Since the source cutoff is `B=s^2+3s+1`, the window begins at the fixed
linear wall distance

\[
 B-(L_s-M_s)=5s-1.                                   \tag{1b}
\]

Also

\[
 B-L_s=\left\lfloor{7s\over2}\right\rfloor.         \tag{1c}
\]

Thus this is genuinely a right-wall phenomenon of linear width, even though
the first relation degree itself is quadratic in `s`.

The balanced-index theorem says that all columns in
`C_0,...,C_(L_s-1)` are independent modulo `B_s`.  At `C_(L_s)`, all `2s`
columns are dependent for odd `s`; for even `s`, precisely the first `s`
arm-flag columns are new and the last `s` are dependent.

## 2. Audited terminal-window law

After adjoining a column basis of `B_s` and the independent Krylov prefix,
express the dependent part of `C_(L_s)` in that basis.  The coefficient of
`C_u` is zero for

\[
                         u<L_s-M_s.                 \tag{2}
\]

Thus the first relation sees only the last `M_s` old packets.  Number those
packets from the left by `j=0,...,M_s-1`.  The active row coordinates in its
`j`-th coefficient block are exactly the terminal arm tail

\[
 \{\max(0,2s-2j-1),\ldots,2s-1\}.                  \tag{3}
\]

For odd `s`, every current-packet column is dependent and the block ranks
are

\[
 r_0=1,\qquad r_j=\min(2j,2s)\quad(j\ge1).          \tag{4}
\]

For even `s`, only the last `s` current-packet columns are dependent and

\[
 r_0=1,\qquad r_j=\min(2j,s)\quad(j\ge1).           \tag{5}
\]

The first `s` new columns are precisely both signs for
`m\le s/2`.  Therefore the parity defect is an arm-depth prefix, not an
upper/lower branch defect.

The modular audits give:

\[
\begin{array}{c|c|c|c}
s&L_s&M_s&\text{nonzero old-block ranks}\\ \hline
2&4&2&1,2\\
3&9&4&1,2,4,6\\
4&15&5&1,2,4,4,4\\
5&24&7&1,2,4,6,8,10,10.
\end{array}                                           \tag{6}
\]

The row supports in (3), not merely the ranks, were checked.  They are
independent of the arbitrary choice of a basis for `B_s`: once the old
Krylov prefix is independent, its coordinates in the direct sum with the
base are unique.

## 3. Why this is the correct all-order lemma

The original independence determinant has about

\[
 2sL_s\sim2s^3
\]

residual columns.  Equations (2)--(3) replace its terminal relation problem
by a Ferrers window with only

\[
 2sM_s\sim3s^2                                      \tag{7}
\]

old residual coordinates.  Equations (1a)--(1c) locate this entire window
inside the final `5s-1` source positions.  Its successive arm tails have odd
sizes
`1,3,5,...`, exactly the coefficient flag of the monic chain polynomials

\[
 P_{2m-1}=(2+z)^{m-1}(1+z)^m,
 \qquad
 P_{2m}=(2+z)^{m-1}(1+z)^{m+1}.                     \tag{8}
\]

Consequently the remaining proof can be isolated as the following
**arm-tail window lemma**:

1. finite-wall causality eliminates all packets before (2);
2. the coefficient matrix on the Ferrers support (3) has ranks (4)--(5);
3. its last nonzero maximal minors are units after the monic normalization
   of (8).

Items 2--3 should be approachable by the same degree-flag triangularity that
proved the determinant-one chain cofactor in Note 1198.  Item 1 is the
finite-wall part and must use the pure Padé Popov prefix theorem of Note
1137; formal-series independence alone does not imply it.

If this lemma is proved, the terminal relation classification plus radial
translation gives the no-relation bound below `L_s`; the total length then
forces exactly the balanced controllability indices of Note 1201.  This is
strictly smaller than the previous all-prefix rank assertion, but it is not
yet an all-order proof: (2)--(5) are currently exact finite evidence, and
the translation-to-terminal injectivity still has to be included in the
lemma.

## 4. Verification

The diagnostic is

```text
python tools/inspect-pade-attachment-relation.py 2 3 4 5 --prime 1009
```

It constructs the quotient coordinates without assuming the prefix formula,
checks that the prefix used as coordinates has full column rank, and reports
the block ranks and exact arm-coordinate supports.
