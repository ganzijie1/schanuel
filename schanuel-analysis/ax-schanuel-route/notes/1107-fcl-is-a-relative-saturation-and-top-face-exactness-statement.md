# FCL is a relative saturation and top-face exactness statement

Status: `FCL(s,n)` is formulated as an exact statement about the embedded
old-row image, not as deletion of old monomial labels.  A necessary
coordinate warning is now explicit: `T,X,Y` act naturally on the free
coefficient-label module, whereas the old-row image lies in the dual of
the source-column space.  They act on that image only after an
intertwining/transport lemma has been proved.  Conditional on that lemma,
three finite defects are isolated: failure of `x`-successor invariance,
bounded radial saturation, and loss of a half-staircase initial symbol on
the top face `q=J`.  Their vanishing reduces the actual half Schur block
to a reciprocal-factorial Ferrers minor.  Note 1106 then proves the minor
nonzero.  Neither the transport lemma nor the three vanishings are
currently proved for the actual old-row image.

## 1. The relative module, not a label ideal

Work over `k=Q`.  Fix `s,n` and a finite coefficient window containing all
lower, old-boundary, and current rows needed for the shell.  Let

\[
 \mathscr C=\mathscr C_{s,n}
\]

be the free coefficient-label space (or its proved toric contraction).
Its basis carries `(q,d)` labels and the label operators

\[
 T_{lab}:(q,d)\mapsto(q+1,d),\quad
 X_{lab}:(q,d)\mapsto(q+1,d+1),\quad
 Y_{lab}:(q,d)\mapsto(q+1,d+2).                 \tag{1}
\]

where maps leaving the finite window are zero.  In the associated graded,

\[
 X_{lab}^2=T_{lab}Y_{lab}.                      \tag{2}
\]

Let `S` be the actual finite source-column space and put `M=S^vee`, the
space in which coefficient rows live.  The full transpose coefficient map
is

\[
 \partial:\mathscr C\longrightarrow M.                         \tag{3}
\]

The output filtration induces an image filtration on `M`,

\[
 F_{\le q}M:=\partial(F_{\le q}\mathscr C),                    \tag{4}
\]

after replacing `M` by `im(partial)` if necessary.  This filtration is
well defined.  It does **not** by itself transport the three label
operators to `M`.

Let

\[
 \partial_{old}:C_1^{old}\longrightarrow M
\]

be the actual transpose coefficient map of the lower rectangle and all
earlier boundary layers, in the fixed saturated/honest source chart.  Put

\[
 \boxed{O=\operatorname {im}\partial_{old}\subset M.}          \tag{5}
\]

The first exact sequence is

\[
 C_1^{old}\xrightarrow{\partial_{old}}M
 \longrightarrow M/O\longrightarrow0.                         \tag{5a}
\]

Nothing in (3)--(5) identifies `O` with the span of basis vectors carrying
old `(q,d)` labels.  Such a replacement would change the problem.

Let

\[
 \theta_n:k^{\mathcal T_n}\longrightarrow M                   \tag{6}
\]

be the proved triangular `Z,Q` packet, where

\[
 \mathcal T_n=\{(i,j):1\le i\le n,\ 0\le j<i\}.                \tag{7}
\]

Write `Theta_n=im(theta_n)` and

\[
 A=O+\Theta_n,
 \qquad Q=M/A.                                                  \tag{8}
\]

Adding the triangle gives the exact relative sequence

\[
 0\longrightarrow
 {\Theta_n\over O\cap\Theta_n}
 \longrightarrow {M\over O}
 \longrightarrow Q\longrightarrow0.                           \tag{9}
\]

Choose label lifts of the half packet,

\[
 \widetilde\eta_n:k^{\mathcal H_n}\longrightarrow\mathscr C,
 \qquad \eta_n=\partial\widetilde\eta_n,
 \qquad
 \mathcal H_n=\{(i,j):1\le i\le n,\ 0\le2j<i\}.              \tag{10}
\]

The actual half Schur map is exactly the composite

\[
 \bar\eta_n:k^{\mathcal H_n}\xrightarrow{\eta_n}M
 \longrightarrow Q.                                           \tag{11}
\]

Choosing old and triangle pivots and writing a matrix for (11) recovers
the usual Schur complement.  Thus (11) is basis independent.

## 2. The top face and the joint cofactor

The current line is the top filtered face

\[
 \operatorname {Top}_J(Q)
 :=\operatorname {gr}_J^FQ
 ={F_{\le J}Q\over F_{\le J-1}Q}.              \tag{12}
\]

Equivalently, before quotienting,

\[
 \operatorname {Top}_J(Q)
 \cong {F_{\le J}M\over F_{\le J-1}M+(A\cap F_{\le J}M)}.     \tag{13}
\]

For every half cell `h`, let `L_h^(lab)` be its prescribed product of
label operators lifting it to filtration `J`, as in the quadratic
component of Notes 1091 and 1104.  This construction is made before
passing to source coordinates.  Put

\[
 V_J=\operatorname {span}\{\partial L_h^{lab}
       \widetilde\eta_n(h):h\in\mathcal H_n\}
 \subset F_{\le J}M.                                           \tag{14}
\]

The Newton initial half map is

\[
 \sigma_H:V_J/(V_J\cap A)\longrightarrow\operatorname {Top}_J(Q). \tag{15}
\]

Its kernel has the exact intersection description

\[
 \boxed{
 E_J={V_J\cap(A+F_{\le J-1}M)\over V_J\cap A}.}                \tag{16}
\]

Thus `E_J=0` says precisely that no nonzero half combination is pushed
below the top face by old-plus-triangle elimination.  This is the initial-
module exclusion of Note 1091, written without choosing leading monomial
labels.

If the triangle block is placed before the half block, the associated-
graded joint cofactor is block triangular exactly when `E_J=0`; its lower
diagonal block is a matrix of (15).

## 3. Successor closure and radial saturation

The operators used below are not supplied merely by the `(q,d)` labels.
For `U_lab` equal to `T_lab,X_lab,Y_lab`, an operator `U_hat` on `M=im
partial` satisfying

\[
 \boxed{\widehat U\,\partial=\partial U_{lab}}                 \tag{16a}
\]

exists if and only if

\[
 \boxed{U_{lab}(\ker\partial)\subset\ker\partial.}             \tag{16b}
\]

Indeed, (16b) is exactly the condition that
`U_hat(partial c):=partial(U_lab c)` be independent of the chosen label
representative.  If all three operators descend, their toric relation also
descends.  This is the missing intertwiner/transport issue.  Until (16b)
is proved, expressions such as `XA`, `(A:T^r)`, and multiplication by
`(1+X)^2` in the source-coordinate quotient are undefined.

For the rest of Sections 3--6 assume these transported operators exist,
write them as `T,X,Y`, and assume they preserve the chosen finite window.

The finite Pascal factor `(1+X)^2` can be removed on the quotient only if
`X` descends to it.  Define the successor defect

\[
 \epsilon_X:A\longrightarrow M/A,
 \qquad a\longmapsto Xa\bmod A.                                \tag{17}
\]

Then

\[
 \boxed{\epsilon_X=0\iff XA\subset A.}                         \tag{18}
\]

Under (18), `X` is nilpotent on the finite quotient `Q`, so `(1+X)^2` is
an automorphism of `Q`, with inverse the finite truncation of
`(1+X)^(-2)`.  This is the exact meaning of `x`-successor closure.  It is a
statement about `O+Theta_n`, not about closure of a set of labels.

To remove the extra radial factors in `X^2=TY`, multiplication by `T`
must first descend to `Q`.  Define

\[
 \epsilon_T:A\longrightarrow M/A,
 \qquad a\longmapsto Ta\bmod A.                                \tag{19}
\]

Thus `epsilon_T=0` if and only if `TA subset A`.  Under this hypothesis,
the standard colon exact sequence is

\[
 0\longrightarrow{(A:T)\over A}
 \longrightarrow Q\xrightarrow{T}Q
 \longrightarrow {M\over A+TM}\longrightarrow0,               \tag{20}
\]

with the evident restriction to the part of the window on which `T` is
defined.  The finite wall makes `T` nilpotent, so the infinite colon
`(A:T^infinity)` would be the wrong object: eventually every class is
killed by truncation.

Let `V_r` be the span of the selected half vertices from which exactly
`r` radial factors must be cancelled, with all intermediate translates
still retained in the chosen window.  Define the bounded defects

\[
 \boxed{
 E_T^{(r)}={ (A:T^r)\cap(A+V_r)\over A},
 \qquad
 E_T=\bigoplus_{r\ \mathrm{used}}E_T^{(r)}.}                   \tag{21}
\]

Then `E_T=0` says exactly that the required finite radial cancellations
are injective on the selected half strings.  It makes no false global
torsion-free assertion about the truncated module beyond the wall.

## 4. Exact FCL criterion

The preceding definitions give a finite, basis-independent version of the
filtered closure lemma.

### Relative FCL theorem

Assume the transport identities (16a), the already-proved raw endpoint identity

\[
 t^{-1}B_d=A_d(1+X)^2\mathcal A(Y),
 \qquad
 \mathcal A(Y)={e^Y-1\over Y},                                  \tag{23}
\]

and the triangularity of `theta_n`.  Then the actual half Schur block of
(11), after Newton filtration, is unitriangularly and diagonally equivalent
to a reciprocal-factorial Ferrers minor

\[
 R_{ij}={1\over(r_i+c_j)!},
 \qquad r_0<\cdots<r_{h-1},\quad c_0<\cdots<c_{h-1},             \tag{24}
\]

if and only if the following hold on the selected finite packet:

1. **relative successor closure:** `epsilon_X=0`;
2. **bounded relative radial saturation:** `epsilon_T=0` and `E_T=0`;
3. **pure-`Y` flag strictness:** `E_J=0` not only for the full packet but
   for every prefix in increasing pure `Y` order; the successive source
   and wall graded pieces are one-dimensional and have distinct orders.

Here `h=|H_n|` for the cumulative packet, or `h=ceil(n/2)` for one shell.

**Proof.**  Condition 1 makes `(1+X)^2` an induced unipotent automorphism
of `Q`, so it can be removed by determinant-one operations.  Condition 2
allows every `T^ell Y^ell` half string to be divided by its radial
`T^ell` without identifying a nonzero class with zero.  The remaining
operator is `A(Y)`.  Its coefficient from pure order `c_j` to pure order
`r_i` is `1/(r_i+c_j)!`, after the harmless common index shift caused by
`A(Y)=sum Y^m/(m+1)!`.  Prefix strictness in condition 3 says the two
`Y`-order filtrations survive in `Top_J(Q)`; changing their lifts only
multiplies the coefficient matrix by unitriangular matrices.  Newton
changes of complete filtered fibers are likewise unitriangular with
diagonal one, proving the forward equivalence.

Conversely, an equivalence to (24) gives a full-rank top symbol.  A failure
of condition 3 creates a top-symbol kernel.  A `T`-torsion class in the
selected half sector makes one of the purported pure `Y` strings vanish
after radial cancellation, contradicting full rank.  Finally, if
`epsilon_X` is nonzero, multiplication by `(1+X)^2` is not well-defined on
`Q`; if `epsilon_T` is nonzero, radial cancellation is not well-defined
there either.  Thus all three conditions are necessary for this **relative
factorization procedure**.                                      \(\square\)

The last qualification matters: an accidental numerical equality of one
minor with (24) would not by itself imply successor closure.  The theorem
is an equivalence between FCL as a quotient-compatible factorization and
the three defects above.

By Note 1106 every matrix (24) is strictly sign regular.  Hence the three
conditions imply the desired half cofactor is nonzero, with sign
`(-1)^(h(h-1)/2)` times the declared row/column sorting sign.

## 5. Finite rank tests

There is a preliminary transport test.  One must export the **full** exact
coefficient map `partial`, not only its old-row submatrix, compute a basis
`K` of `ker partial`, and verify

\[
 \partial U_{lab}K=0,
 \qquad U_{lab}\in\{T_{lab},X_{lab},Y_{lab}\}.                  \tag{24a}
\]

Only after (24a) may the transported operator matrices be constructed by
(16a).  The remaining three conditions are then directly checkable without
a Smith recomputation.  Represent `A` by a column matrix in `M`.

* Successor and radial invariance are respectively

\[
 \operatorname {rank}[A\ XA]=\operatorname {rank}A,
 \qquad
 \operatorname {rank}[A\ TA]=\operatorname {rank}A.             \tag{25}
\]

* For every radial power `r` actually used by a half string, saturation on
  a selected subspace `V subset V^(half)` is the kernel equality

\[
 \boxed{
 \{v\in V:T^rv\in A\}=V\cap A.}                               \tag{26}
\]

  Both sides are kernels of explicit augmented matrices.

* Top-face strictness for a prefix `V_(J,p)` is the intersection equality

\[
 \boxed{
 V_{J,p}\cap(A+F_{\le J-1}M)=V_{J,p}\cap A.}                   \tag{27}
\]

  Requiring (27) for every pure-`Y` prefix, with rank increasing by one at
  each selected order, is exactly the flag version of condition 3.

Equations (25)--(27), followed by reading the surviving `Y` orders, are a
complete finite test of relative FCL.  They keep radial saturation and
top-face strictness separate; merging them into a naive colon at the
truncated top would be wrong because `T` is nilpotent at the wall.

## 6. The two missing lemmas, in logical order

Before any saturation statement on the source-coordinate quotient, one
must prove:

> **Intertwiner transport lemma `ITL(s,n)`.**  On a coefficient window
> large enough for every required lift, `ker(partial)` is stable under
> `T_lab,X_lab,Y_lab`.  The induced operators (16a) preserve the image
> filtration and the selected finite subquotient.

Only conditional on `ITL(s,n)` is the following assertion defined.

> **Old-image saturated-successor lemma `OSSL(s,n)`.**  For
> `A=im(partial_old)+Theta_n` in the fixed PHF-compatible chart,
> `XA subset A` and `TA subset A` on the selected window, (26) holds for
> every required radial depth, and (27) holds with one-dimensional rank
> jumps for every pure-`Y` prefix of the half packet.

`ITL(s,n)` plus `OSSL(s,n)` is sufficient for `FCL(s,n)` by Section 4.
These are minimal in the following sense:

* without `ITL`, label multiplication has no induced meaning on the actual
  old-row image, so even the expression `XA` is undefined;

* dropping `X A subset A` leaves the honest `A_(d+1)` overlap of Note
  1100;
* dropping radial saturation leaves the uncancellable `T^ell` factor of
  Note 1104;
* dropping (27) allows an old-row combination to acquire a selected top
  pivot, exactly the backflow of Notes 1091--1095.

The second lemma concerns the embedded image (5), while the first concerns
the kernel of the full coefficient map (3).  Smith lengths, invariant
factors, and support cones do not determine it, so none of them can replace
the transport test (24a) and rank tests (25)--(27).

## 7. What is and is not verified on small pages

The existing exact audits through `s=3,n=3` verify:

* the triangle and half cardinalities;
* the raw quadratic components and their first top-reaching vertices;
* distinct candidate half pivots in the fixed modular RREF chart.

They verify neither `ITL` nor `OSSL`: those audits record the resulting
pivots but do not export the full rational coefficient map and label-shift
matrices needed for (24a).  The old-row matrix alone would still not define
`X,T,Y` on its row image.  Claiming a small-page proof from label lists alone
would repeat the error of replacing `O` by a monomial label ideal.

The next computational step is therefore precise: export the full exact
rational coefficient map `partial`, the old-row restriction, and the three
label-shift matrices.  First test (24a) and construct the induced operators;
only then evaluate (25)--(27).  No further determinant identity or Smith
calculation is required.
