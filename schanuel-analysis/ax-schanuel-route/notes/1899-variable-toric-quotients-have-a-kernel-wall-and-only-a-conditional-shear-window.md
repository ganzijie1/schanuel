# Note 1899. Variable toric quotients have a kernel wall and only a conditional shear window

## 1. Scope

Note 1897 rules out fixed and bounded-complexity toric quotients.  This note
audits the remaining possibility in which the integer matrices themselves
depend on the power parameter `r`.  There are two genuinely different kinds
of growth:

* growth of the finite transverse kernel, measured by a determinant or an
  appropriate kernel index;
* unimodular distortion, whose matrix norm can grow although its determinant
  stays one.

The first has an unconditional degree cost.  The second is not ruled out by
degree alone, but ordinary transport of equations through it gives exactly no
height gain.  What remains is a narrow *conditional ledger window*, not a
construction and not a proof of Schanuel's conjecture.

Throughout, degrees are computed in a fixed toric compactification.  Torus
translations preserve the chosen degree.

## 2. The exact finite-kernel packet

Let `T=G_m^n`, let

\[
 \phi_A:T\longrightarrow T,
 \qquad A\in M_n(\mathbf Z),\quad \det A\ne0,
\]

and let `Z` be irreducible.  With `K_A=ker(phi_A)`, one has the exact
set-theoretic identity

\[
 \phi_A^{-1}(\phi_A(Z))=K_A Z
   =\bigcup_{\zeta\in K_A}\zeta Z.                         \tag{2.1}
\]

Two translates in (2.1) agree precisely when their quotient lies in
`Stab(Z)`.  Hence the number of distinct irreducible components is

\[
 N_A(Z)=[K_A:K_A\cap\operatorname {Stab}(Z)].              \tag{2.2}
\]

In particular, if `Stab(Z)` is trivial, then

\[
                    N_A(Z)=|\det A|.                        \tag{2.3}
\]

Every equation obtained solely by pulling back equations of `phi_A(Z)`
vanishes on the whole union (2.1), not on a selected component.  If such
equations form a proper intersection, Bezout therefore has to pay at least

\[
             \deg(K_AZ)=N_A(Z)\deg Z.                       \tag{2.4}
\]

Consequently an efficient packet of total intersection degree
`O(deg Z)` requires `N_A(Z)=O(1)`.  Thus an unbounded determinant is an
unconditional no-go whenever the stabilizer does not absorb the kernel.  In
the general case the correct obstruction is the transverse index (2.2), not
the raw determinant.

This also identifies the component-isolation bill: quotient equations alone
cannot distinguish the `N_A(Z)` translates.  Any claimed saving must include
additional equations that isolate the desired component.

## 3. Smith factors separate expansion from shear

Write a Smith decomposition

\[
                         A=UDV,
 \qquad U,V\in GL_n(\mathbf Z),
 \quad D=\operatorname {diag}(d_1,\ldots,d_n).              \tag{3.1}
\]

The diagonal part controls the finite kernel.  By contrast, unimodular
matrices can have arbitrarily large norm.  For example

\[
 U_Q=\begin{pmatrix}1&Q\\0&1\end{pmatrix},
 \qquad \det U_Q=1.                                         \tag{3.2}
\]

Large norm is therefore not itself a degree obstruction.

There is, however, no saving from merely transporting an old equation.  If
`F` is an equation before the coordinate change and

\[
                    G=F\circ\phi_{U^{-1}},
\]

then

\[
                    G\circ\phi_U=F                           \tag{3.3}
\]

exactly.  Monomial substitution by a full-row-rank integer matrix injects
the exponent lattice.  It preserves the coefficient multiset and its
coefficient height; only the support geometry and the degree in a chosen
compactification change.  Thus a target-side unimodular gauge cancels on
pullback, and its *actual post-cancellation amplification is one*.

The only branch not eliminated here is a source-side, `r`-dependent shear
with bounded transverse kernel, together with genuinely new low-height
equations for the distorted image.  Geometry alone does not produce those
equations.

## 4. Several quotients: a rigorous dimension skeleton

The following part is useful because it shows where all natural power-degree
exponents are already spent.  Let

\[
 \phi_j:T^n\to T^{m_j},\qquad C_j\subset T^{m_j},
 \qquad e_j=\dim C_j,
\]

and put `S_j=Stab(C_j)^0`, `s_j=dim S_j`.  Let `B` be an irreducible
component of

\[
                         X=\bigcap_j\phi_j^{-1}(C_j).         \tag{4.1}
\]

Assume `Stab(B)^0=1`.  Consider

\[
 \Phi:T^n\longrightarrow\prod_j(T^{m_j}/S_j).               \tag{4.2}
\]

Then `ker(Phi)` is finite.  Indeed its identity component `H` stabilizes
each inverse image in (4.1), hence stabilizes `X`.  The connected group `H`
acts on the finite set of irreducible components of `X`; a morphism from a
connected variety to this finite discrete set is constant.  Therefore `H`
stabilizes `B`, contradicting `Stab(B)^0=1` unless `H=1`.  It follows that

\[
                    \sum_j(m_j-s_j)\ge n.                    \tag{4.3}
\]

There is an important direction-of-inequality warning.  General intersection
theory gives

\[
                    n-\dim B\ \le\ \sum_j(m_j-e_j),          \tag{4.4}
\]

not the reverse inequality.  To combine (4.3) with a degree budget one must
assume that the packet is nonredundant and has expected codimension.  If
`d=dim B` and

\[
                    \sum_j(m_j-e_j)=n-d,                     \tag{4.5}
\]

then subtraction gives the rigorous bound

\[
                    \sum_j(e_j-s_j)\ge d.                    \tag{4.6}
\]

For a subvariety modulo its connected stabilizer, the natural power-map
degree exponent is `e_j-s_j`.  Thus (4.6) says that a proper, nonredundant
multi-quotient packet already consumes at least the full `r^d` exponent of
`deg([r]B)` when `B` has finite connected stabilizer.  There is no visible
`r`-exponent slack for an additional unbounded pullback factor.

This is a dimension skeleton, not yet a quantitative degree theorem.  To
deduce that every matrix overhead is bounded one still needs a uniform lower
bound saying that the *actual, post-cancellation* pullback/intersection
degree is at least the natural `r`-degree times the relevant transverse
matrix amplification.  Formula (2.4) supplies that bound for a finite-kernel
isogeny packet.  No equally general bound has been proved here for varying
rectangular maps and varying `C_j`.

If (4.5) fails because the presentation is overdetermined, the extra
quotients are redundant at the level of codimension and Bezout products can
grossly overcount.  That is not automatically an escape: it is precisely
where a sharper mixed-degree lower bound is required.  If the combined map
has a positive-dimensional kernel, it cannot isolate a finite-stabilizer
component by quotient equations alone, by the argument above.

## 5. The formal shear window

Suppose an efficient codimension-`c` packet for `B_r=[r]B` has natural
degree

\[
                         \deg B_r=\Theta(r^\kappa),           \tag{5.1}
\]

and let `E_{r,j}` be the *actual post-cancellation* degree amplification of
its `j`-th equation.  Put

\[
                         E_r=(\prod_{j=1}^cE_{r,j})^{1/c}.
\]

The Bezout budget forces

\[
                E_r^c=O(r^\kappa),\qquad
                E_r=O(r^{\kappa/c}).                         \tag{5.2}
\]

A single variable quotient may formally change a normalized-height ledger
from order `r` to `r/E_r`, while charging degree `E_r`.  Hence the only
formal window in which it both tends to little-oh and remains inside (5.2)
is

\[
                      1\ll E_r\lesssim r^{\kappa/c}.          \tag{5.3}
\]

For a finite-stabilizer `d`-fold cut without redundant codimension, Section
4 gives `kappa=d` and shows that the natural quotient-image exponents have
already used this budget.  Therefore (5.3) is not evidence that a shear
exists; it merely records what an escape would have to evade.  Transported
generators have `E_r=1` by (3.3).

## 6. Exact missing input and verdict

An honest variable-quotient escape must prove all of the following:

1. bounded transverse kernel index, or pay the component packet (2.4);
2. genuinely new generators with actual post-cancellation `E_r\to\infty`;
3. the upper budget `E_r=O(r^{\kappa/c})`;
4. exact isolation of `B_r` from every companion component;
5. aggregate coefficient height `o(rE_r)` after all substitutions and
   eliminations;
6. uniform control at every archimedean conjugate and finite place;
7. for a multi-quotient claim, a uniform mixed-degree lower bound linking
   matrix complexity to actual intersection degree.

The resulting trichotomy is therefore:

* a proper torsion image gives ACE, as in Note 1897;
* unbounded transverse kernel index makes a quotient-only packet
  inefficient;
* bounded transverse kernel leaves only an unbounded shear branch, for which
  transported equations give no gain and new structured-height generators
  are presently missing.

Thus variable toric geometry is not completely ruled out, but its only
remaining window is conditional on a new arithmetic construction and a
uniform degree-amplification theorem.  No conditional statement in this
note is a proof of Schanuel's conjecture.

Run

    python tools/check-note1899-variable-toric-quotient-window.py

