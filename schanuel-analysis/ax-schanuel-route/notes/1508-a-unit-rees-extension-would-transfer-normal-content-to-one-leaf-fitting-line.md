# Note 1508. A unit Rees extension would transfer normal content to one leaf Fitting line

## 1. Correct input and outcome

For the order-$r$ excess-normal line, Note 1506 proves only one factor
$p$ when $pr<T$.  Put

\[
 M_r=M_{T,r,B}:=\prod_{\substack{p\notin B\\pr<T}}p.        \tag{1.1}
\]

If the integral symbol on that line is multiplication by $a_r$, the
known assertion is $M_r\mid a_r$, never $M_r^r\mid a_r$.

There are two sharply different transfers from the $R$ normal lines.

1. Collapsing immediately to a one-row presentation takes a gcd and loses
   almost all layerwise content.
2. Keeping an equal-rank filtered two-term complex takes a determinant and
   adds the layerwise valuations.  A unit adjacent extension can moreover
   make its finite cokernel cyclic, hence a single Fitting line.

Thus an algebraic nonsplit transfer is possible.  What is not yet proved is
that its unit extension classes are induced by the actual principal-parts,
Spencer, and leaf-jet complexes with controlled integral height.

## 2. Why a one-row Fitting presentation loses the primes

Let

\[
 \psi:\mathbf Z^R\longrightarrow\mathbf Z,
 \qquad e_r\longmapsto b_r,qquad M_r\mid b_r.               \tag{2.1}
\]

Then

\[
 \operatorname {Fitt}_0(\operatorname {coker}\psi)
       =(b_1,\ldots,b_R),
 \qquad
 v_p=v_p(\gcd(b_1,\ldots,b_R)).                              \tag{2.2}
\]

The forced valuation is a minimum over the layers, not a sum.  Since the
sets of primes in (1.1) are nested,

\[
                       \gcd(M_1,\ldots,M_R)=M_R.             \tag{2.3}
\]

Therefore the universal content visible after a row collapse is only

\[
 \prod_{\substack{p\notin B\\pR<T}}p,
 \qquad \log\gcd(M_1,\ldots,M_R)\sim {T\over R},             \tag{2.4}
\]

rather than

\[
 \prod_{r=1}^R M_r,
 \qquad \log\prod_{r=1}^R M_r
       =\sum_{r=1}^R\vartheta((T-1)/r)\sim TH_R.             \tag{2.5}
\]

No choice of generators repairs (2.2): it is the defining determinantal
ideal of a rank-one target.

## 3. The equal-rank filtered determinant retains the sum

Let $E,F$ be free integral modules of rank $R$, equipped with complete
flags, and let $\Phi:E\to F$ preserve them.  Suppose the maps on the
one-dimensional associated-graded pieces are multiplication by
$a_1,\ldots,a_R\ne0$.  In flag-adapted bases, $\Phi$ is triangular, so

\[
                 \det\Phi=\pm\prod_{r=1}^R a_r.             \tag{3.1}
\]

Consequently

\[
 v_p(\det\Phi)\geq
 m_p:=\min\!\left(R,\left\lfloor{T-1\over p}\right\rfloor\right), \tag{3.2}
\]

exactly the corrected content of Note 1506.  If the filtered map is strict
and the flags are saturated, the induced filtration on its finite cokernel
has graded lengths $v_p(a_r)$, and length additivity gives (3.2) without
choosing a determinant basis.

This is the first required proposition: a strict equal-rank filtered lift
retains the layerwise sum.  Neither commutativity nor a separate column for
each prime supplies such a lift.

## 4. A universal nonsplit Rees model with cyclic cokernel

There is an explicit abstract model.  Let $N$ have ones on the first
superdiagonal and zeros elsewhere, and define

\[
 A(t)=\operatorname {diag}(a_1,\ldots,a_R)+tN.               \tag{4.1}
\]

Assign filtration degree $r$ to the $r$-th basis vector.  The factor
$t$ records the one-step filtration drop.  Then

* $A(0)=\operatorname {diag}(a_r)$ is the normal associated graded;
* $A(1)$ is an integral nonsplit filtered lift;
* $\det A(t)=\prod_r a_r$; and
* the minor using rows $1,\ldots,R-1$ and columns $2,\ldots,R$ is
  $t^{R-1}$, hence equals $1$ at $t=1$.

The last item implies that the $(R-1)$-st determinantal divisor of
$A(1)$ is $1$.  Its Smith form is therefore

\[
              \operatorname {diag}(1,\ldots,1,\prod_r a_r), \tag{4.2}
\]

and

\[
                  \operatorname {coker}A(1)
                  \simeq\mathbf Z/(\prod_r a_r).            \tag{4.3}
\]

Thus the successive layer contents can, in principle, reach one cyclic
Fitting line.  Splitting versus nonsplitting does not change the order of
the finite cokernel, but the unit extension is what makes that cokernel
cyclic rather than a direct sum of the layer quotients.

The abstract matrix alone gives no positive arithmetic slope: its
determinant is still the principal integer \(\prod_r a_r\), hence is
product-formula neutral when measured with the same integral bases at all
places.  It becomes useful only if the geometric determinant-line map and
the analytic norm estimate bound the primitive leaf section more cheaply
than this finite content.  Cyclicity solves a transfer problem, not the
height problem.

## 5. The exact geometric chain-map target

The abstract matrix (4.1) is not yet a geometric construction.  The needed
object is a two-term perfect Rees complex

\[
 \mathcal C_T=[\mathcal E_T\xrightarrow{\Phi_T(t)}\mathcal F_T] \tag{5.1}
\]

over $\mathbf Z[t]$, together with a primitive determinant-line map

\[
 \iota_T:\det(\mathcal C_T)|_{t=1}
          \buildrel\sim\over\longrightarrow L_T^{\rm leaf}, \tag{5.2}
\]

where $L_T^{\rm leaf}$ is the first nonzero leaf-jet/Fitting line.  A
checkable construction must satisfy all of the following.

1. **Associated graded.**  At $t=0$, the $r$-th line map is the actual
   order-$r$ corrected normal symbol $a_r$, with only $M_r\mid a_r$.
2. **Chain compatibility.**  The off-diagonal maps are induced integral
   chain maps or chain homotopies for the Spencer/principal-parts
   differential; they cannot be inserted as formal matrix entries.
3. **Unit adjacent extensions.**  The adjacent extension class maps to a
   unit in every relevant integral chart.  Equivalently, the specified
   $(R-1)$-minor is a unit after saturation.
4. **Strictness and saturation.**  Specialization $t=0,1$ has no hidden
   $t$-torsion and commutes with taking the relevant cokernel.
5. **Leaf determinant identification.**  The map (5.2) is integral and
   primitive.  Any index or denominator in $\iota_T$ must be charged to
   the height ledger.
6. **Height.**  The primitive factors $u_r=a_r/M_r$, the extension
   entries, and $\iota_T$ have a bound below the desired finite content.

Items 2--5 are the missing theorem.  They can be tested at finite order by
Groebner saturation, exact chain identities, determinantal ideals, and
Smith form, but a Schanuel application needs a uniform proof.

## 6. Proposition draft and obstruction

> **Filtered transfer proposition (target).**  For every admissible
> $T,R$, the excess principal-parts complex admits a saturated two-term
> Rees quotient (5.1) of rank $R$ whose graded line symbols are the
> corrected normal symbols $a_r$, whose adjacent extension minor is a
> unit, and whose determinant line maps primitively to the first nonzero
> leaf-jet line.  Then that leaf Fitting line contains the forced integer
> $\prod_{r\leq R}M_{T,r,B}$, with
> $v_p=m_p$ and logarithmic content $\sim TH_R$.

The proposition is algebraically consistent by (4.1)--(4.3), but presently
unproved geometrically.  Conversely, if the actual Rees differential has
no unit $(R-1)$-minor after saturation, or if its determinant-line map
has index containing the same primes, then the transfer to a single leaf
line fails or is height-neutral.  A direct row map necessarily collapses
the sum to the minimum (2.3), so it cannot prove the proposition.

The checker `tools/check-filtered-normal-to-leaf-transfer.py` verifies the
gcd-versus-determinant valuation formulas and the cyclic Smith form of the
unit Rees model.
