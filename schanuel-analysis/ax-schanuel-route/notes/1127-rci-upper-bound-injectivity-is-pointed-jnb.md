# RCI upper-bound injectivity is pointed JNB

## 1. Correct endpoint object

Note 1126 proves that, after removing the common nonunit `x=tw`, the complete
finite-cap endpoint cone has one normalized root and no positive homology:

\[
 H_0(C_\partial)=\mathcal A e_0,
 \qquad H_i(C_\partial)=0\quad(i>0),           \tag{1}
\]

where

\[
 e_0=e_{(a,r,v)=(0,0,0)}.                    \tag{2}
\]

After restoring `x` on the finite source fan, the only ambiguity is

\[
 \operatorname{Ann}(x)e_{B-1,0,0,0}.         \tag{3}
\]

Thus the endpoint obstruction is cyclic.  The ordinary and half/Ferrers
arms are coefficient monomials multiplying the same root; they are not two
homology generators arising from the `R/H` kernel.

Accordingly, Notes 1123--1125 provide useful numerical Ferrers counts but
their two-homology-arm interpretation is superseded by (1)--(3).

## 2. Formal masked root space

The normalized targetwise contraction of Note 1126 suggests applying the
same contraction to the actual intermediate Ferrers mask while retaining
the common `x` filtration.  Notes 1120--1122 prove successor closure of the
row-label strings and the required `q,d` cutoffs.  They do **not** prove
compatibility with the finite source-`u` wall: the `S`-section can cross
that wall at `u=B-1` (Note 1121).  Thus the following is the candidate root
normal-form space, not yet an unconditional quotient of the honest masked
row module.

Denote the resulting coefficient space by

\[
 \mathfrak R_s.                               \tag{4}
\]

Its standard cells are the top rims, ordinary rims, and odd boundary cells
of Note 1111.  Hence

\[
 \dim\mathfrak R_s=c_s,                       \tag{5}
\]

with

\[
 c_{3h}=3h^2+7h,
 \quad c_{3h+1}=3h^2+9h+2,
 \quad c_{3h+2}=3h^2+11h+6.                  \tag{6}
\]

The two apparent arms in this count are two regions of the coefficient
Ferrers mask on the one cyclic module (4).

Before imposing the finite source wall, the normalized cone has an exact
normal-form map

\[
 \operatorname{NF}_{\rm form}:
 \mathcal K_s^{\rm mask}\longrightarrow\mathfrak R_s,           \tag{7}
\]

whose zero kernel consists of normalized cone boundaries.  Targetwise
contractions (5) of Note 1126 prove this statement on every
successor-closed normalized coefficient module.  Passing (7) through the
honest finite mask is precisely where the cyclic ambiguity (3), and hence
the pointed leakage map below, enters.  In particular, (5) is a proved
combinatorial count for the candidate root word; it is not by itself a
proof that every actual common row has that normal form.

## 3. Actual evaluation and old-row reduction

Let

\[
 \operatorname{Eval}_s:
 \mathcal K_s^{\rm mask}\longrightarrow V_s^*                \tag{8}
\]

be evaluation in the honest finite Newton source matrix.  Choose the old
pivot minor and let

\[
 \rho_A:V_s^*\longrightarrow V_s^*/\operatorname{row}(L_s^0) \tag{9}
\]

be its Schur reduction.  The actual pointed leakage map is

\[
 \lambda_s=\rho_A\operatorname{Eval}_s
 \big|_{\operatorname{Ann}(x)e_{B-1,0,0,0}}. \tag{10}
\]


The desired endpoint-symbol map on actual common rows would send an
evaluated class to its root normal form:

\[
 \operatorname{Sym}_s:
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s^0)
 \longrightarrow\mathfrak R_s.               \tag{11}
\]

The issue is first well-definedness, and then filtered injectivity.  A formal boundary has zero
normal form in (7), but after evaluation and old-row reduction it can leave
a nonzero early Schur column.  Conversely, two different root coefficients
can acquire the same actual old-row class.  Both failures are measured by
(10).

Thus the exact condition needed for (11) as a realization of the
*prescribed root flag* is

\[
 \boxed{
 \operatorname{gr}_{\rm root}(\rho_A\operatorname{Eval}_s)
 \text{ has the prescribed root-prefix pivots and no earlier pivots}.} \tag{12}
\]


## 4. Equivalence with pointed JNB

Order the root coefficient cells by the complete source filtration.  Let

\[
 p_1<\cdots<p_c                              \tag{13}

\]

be the prescribed positions of the formal root/Ferrers word.  If `S` is the
relative Schur matrix after old-row reduction, condition (12) says

\[
 \boxed{
 \operatorname{rank}S_{\le p}
 =\#\{i:p_i\le p\}
 \quad\text{for every source prefix }p.}      \tag{14}
\]


After eliminating the first `i-1` prescribed pivots, this is equivalently

\[
 \bar S_q=0\quad(p_{i-1}<q<p_i),
 \qquad \bar S_{p_i}\ne0.                    \tag{15}
\]


Equations (14)--(15) are exactly pointed JNB, or pointed QRSB in the Schur
chart, as proved in the other Note 1122.  Therefore, once the formal-to-
actual comparison map is fixed and is filtration preserving,

\[
 \boxed{
 \operatorname{Sym}_s\text{ realizes the prescribed strict filtered root flag}
 \quad\Longleftrightarrow\quad
 \text{pointed JNB holds on the root flag}.}  \tag{16}
\]


Here "prescribed strict filtered root flag" includes both the injectivity
and the assertion that the associated-graded jumps are the specified root
cells (13).  With that definition, (16) is a genuine equivalence: pointed
JNB gives (14), while the prescribed strict flag reads back as (14).

Plain kernel-zero or terminal injectivity is weaker.  It sees only the
terminal rank of `S`; an earlier unintended pivot can preserve that rank
while violating (14).  Thus

\[
 \ker\operatorname{Sym}_s=0
 \quad\not\Longleftrightarrow\quad
 \text{pointed JNB}                           \tag{17}
\]

without the prescribed associated-graded/zero-jump clause.  This is the
same distinction as unpointed QRSB versus pointed QRSB in Note 1122.

Consequently the old-intersection upper bound is presently conditional:

\[
 \text{pointed JNB}
 \Longrightarrow
 \dim(E_s\cap L_s^0)\le\dim\mathfrak R_s=c_s. \tag{18}
\]


The normalized cone alone does not prove (18), because it is computed
before the actual map (8)--(9).

## 5. The current strip

The current rows are

\[
 H_{J,d},\qquad2\le d\le D.                   \tag{19}
\]


Their formal labels are the next common-`x` successors of
`H_(J-1,d-1)`, but this does not prove that they extend the same component
after old-row Schur reduction.  The predecessor can acquire an early
leakage term under (9), exactly as in (15).

Let `S^+` be the relative Schur matrix with the current strip appended.  The
no-growth identity

\[
 E_s\cap L_s=E_s\cap L_s^0                   \tag{20}
\]

cannot be inferred from this formal successor relation.  A sufficient
filtered statement is that the comparison diagram extends through the
current strip with no unprescribed root jump.  In a Schur chart this is the
current-strip extension of the same pointed JNB flag:

\[
 \operatorname{rank}S^+_{\le p}
 -\operatorname{rank}S_{\le p}
 =\text{the prescribed current gain at every prefix}.          \tag{21}
\]


A terminal nonzero minor alone gives only unpointed QRSB and does not imply
(21).  Hence the earlier argument that the current row merely lengthens a
formal path is insufficient.  Until the precise current-row/current-column
Schur convention is fixed in the comparison diagram, (21) should be read
as the required filtered extension, not as an independently proved
equivalence with (20).

Conditional on pointed JNB and its current extension,

\[
 \dim(E_s\cap L_s)\le c_s,
 \qquad E_s\cap L_s=E_s\cap L_s^0.            \tag{22}
\]


## 6. Audit conclusion

The status of the RCI upper bound is therefore:

1. **proved formally:** the normalized endpoint cone is cyclic and has no
   positive homology;
2. **proved combinatorially:** the masked root coefficient space has `c_s`
   standard cells;
3. **not yet proved after actual evaluation:** realization of the
   prescribed strict filtered root flag (plain kernel-zero is weaker);
4. **equivalent missing statement:** pointed JNB for the relative old-row
   Schur flag;
5. **current strip:** requires the same flag statement extended through the
   final current columns.

Thus no unconditional all-`s` RCI upper bound follows from the single-root
cone alone.  Proving pointed JNB would validate the old-intersection upper
bound and control the endpoint leakage left in the containment argument;
eliminating current-strip growth additionally requires its pointed current
extension.
