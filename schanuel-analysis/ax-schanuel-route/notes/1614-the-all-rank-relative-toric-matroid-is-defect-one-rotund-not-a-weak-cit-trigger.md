# Note 1614. The all-rank relative toric matroid is defect-one rotund, not a weak-CIT trigger

## 1. Verdict

Continue in the algebraic-direction branch of Notes 1608 and 1610:

\[
 a_i=\alpha_i\lambda,\qquad
 b_i=e^{\alpha_i\lambda},\qquad
 K=\overline{\mathbf Q}(\lambda),                     \tag{1.1}
\]

where the \(\alpha_i\in\overline{\mathbf Q}\) are
\(\mathbf Q\)-linearly independent, \(\lambda\) is transcendental, and a
hypothetical minimal counterexample satisfies

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b)=n-1,\qquad
 \operatorname {trdeg}_{K}K(b)=n-2.                   \tag{1.2}
\]

The rank-\((n-1)\) theorem of Note 1610 extends to every proper integer
frame:

> If \(M\in\operatorname {Mat}_{k,n}(\mathbf Z)\) has row rank \(k\), with
> \(1\le k\le n-1\), then
> \[
>              \operatorname {trdeg}_{K}K(b^M)\ge k-1. \tag{1.3}
> \]

The loss of one is sharp.  For \(k=n-1\), equality holds.  For
\(k\le n-2\), the image rank is either \(k-1\) or \(k\).

This is precisely a **defect-one proper-rotund** polymatroid.  It is weaker
than ordinary toric rotundity by one dimension and does not by itself imply
multiplicative freeness.  Existing unconditional weak CIT theorems classify
the subgroup directions which contain already-existing atypical
components.  They do not create such a component, turn the whole variety
into a torus coset, or imply recurrence under power maps.

Indeed, for \(n\ge3\) the full-dimensional torus-coset conclusion is
already incompatible with (1.3): a codimension-two torus coset has two
independent constant characters, whereas (1.3) permits at most one.
An explicit free curve in \(\mathbf G_m^3\) satisfies every required
proper-frame projection inequality, has trivial stabilizer, is not a torus
coset, and is invariant under no nontrivial power map.  Thus weak CIT cannot
supply the missing recurrence from the rank inequalities alone.

## 2. The arbitrary-rank theorem

For a rank-\(k\) integer matrix \(M\), put

\[
 \beta=M\alpha,\qquad
 b^M=\left(\prod_i b_i^{M_{1i}},\ldots,
           \prod_i b_i^{M_{ki}}\right).                \tag{2.1}
\]

### Theorem 2.1

For every \(M\) of rank \(k\), where \(1\le k\le n-1\),

\[
 k-1\le
 \operatorname {trdeg}_{K}K(b^M)
 \le\min(k,n-2).                                       \tag{2.2}
\]

For \(k=n-1\), both sides equal \(n-2\).

### Proof

The entries of \(\beta\) are rationally independent.  Indeed, if
\(c\in\mathbf Q^k\) and \(cM\alpha=0\), rational independence of the
\(\alpha_i\) gives \(cM=0\); row independence of \(M\) then gives \(c=0\).

Lower-arity Schanuel applies because \(k<n\):

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\beta\lambda,b^M)\ge k.          \tag{2.3}
\]

Every nonzero coordinate \(\beta_j\lambda\) generates \(K\) over
\(\overline{\mathbf Q}\), since \(\beta_j\) is nonzero algebraic.  Removing
the one transcendence degree of \(\lambda\) from (2.3) proves the lower
bound \(k-1\).  The field is generated over \(K\) by \(k\) elements and is
a subfield of \(K(b)\), whose transcendence degree is \(n-2\).  This proves
the upper bound.  At \(k=n-1\), the two bounds coincide.  \(\square\)

The restriction \(k\le n-1\) is essential.  At \(k=n\), lower-arity
Schanuel is unavailable and (1.2) gives relative rank \(n-2<n-1\).

## 3. Character lattice and polymatroid consequences

Let

\[
 \mathcal B_\lambda=\operatorname {Zcl}_{K}(b)
 \subset\mathbf G_{m,K}^n,\qquad
 r(M)=\dim\overline{\pi_M(\mathcal B_\lambda)}.         \tag{3.1}
\]

Then Theorem 2.1 says

\[
                         k-1\le r(M)\le\min(k,n-2)
 \quad(\operatorname {rank}M=k<n).                     \tag{3.2}
\]

In particular:

1. every rank-\((n-1)\) character projection is generically finite;
2. every proper quotient loses at most one dimension from its character
   rank;
3. if
   \[
   \Lambda_{\rm alg}
   =\{m\in\mathbf Z^n:b^m\in\overline K^{\,\rm alg}\}, \tag{3.3}
   \]
   then \(\operatorname {rank}\Lambda_{\rm alg}\le1\).

For the third statement, two independent members of
\(\Lambda_{\rm alg}\) would form a rank-two matrix whose image has relative
transcendence degree zero, contradicting (1.3).

A torus coset of dimension \(n-2\) is cut out by a saturated lattice of
rank two.  Its generic point therefore has two independent algebraic
characters.  Hence

\[
 \boxed{\mathcal B_\lambda\text{ is not a full-dimensional torus coset}}
 \qquad(n\ge3).                                       \tag{3.4}
\]

For \(n=2\), the relative locus is zero-dimensional and this observation
has no force.

## 4. Exact comparison with rotundity and freeness

For a subvariety
\[
 W\subset\mathbf G_a^n\times\mathbf G_m^n,
\]
ordinary exponential rotundity requires, for every rank-\(k\) integer
matrix \(M\),

\[
                         \dim[M](W)\ge k,               \tag{4.1}
\]

where \([M](x,y)=(Mx,y^M)\).  Additive freeness excludes rational affine
additive relations, and multiplicative freeness excludes containment in a
coset \(y^m=c\) of a proper torus subgroup.

For the algebraic-direction minimal locus, \(Mx=(M\alpha)\lambda\)
contributes one dimension.  Equation (1.3) therefore gives

\[
                         \dim[M](V)\ge1+(k-1)=k
                         \qquad(k<n).                   \tag{4.2}
\]

Thus \(V\) is rotund in every **proper** integer quotient.  It fails the
full-rank condition because

\[
                         \dim V=n-1<n.                  \tag{4.3}
\]

This is the defect-one circuit version of rotundity, not a rotund variety
in the standard strong exponential-algebraic-closedness axiom.

The \(\mathbf Q\)-independence of \(\alpha\) gives additive freeness.
Multiplicative freeness is not forced: (3.3) allows one nonzero algebraic
character.  On the subbranch \(\Lambda_{\rm alg}=0\), the relative toric
locus is multiplicatively free, but Sections 5 and 6 show that even adding
freeness does not create recurrence.

These definitions and their role in exponential fields are stated in
Kirby--Zilber, [*Exponentially Closed Fields and the Conjecture on
Intersections with Tori*](https://arxiv.org/abs/1108.1075), and in
Kirby--Macintyre--Onshuus, [*The algebraic numbers definable in various
exponential fields*](https://arxiv.org/abs/1101.4224).

## 5. What unconditional weak CIT actually says

For a fixed algebraic family \(U_p\) in a semiabelian variety, Kirby's
weak CIT gives a finite list of proper algebraic subgroups \(J_i\) such
that every already-existing atypical component of

\[
                         U_p\cap cH                    \tag{5.1}
\]

is contained in a translate of one of the \(J_i\), with codimension
controlled by its excess.  See Theorem 4.6 of Kirby,
[*The theory of the exponential differential equations of semiabelian
varieties*](https://arxiv.org/abs/0708.1352).  The toric precursor is
Zilber, [*Exponential Sums Equations and the Schanuel
Conjecture*](https://doi.org/10.1112/S0024610701002861), Corollary 3.

Bombieri--Masser--Zannier's structure theorem similarly describes the
positive-dimensional anomalous locus of a fixed torus subvariety; see
[*Anomalous Subvarieties--Structure Theorems and
Applications*](https://doi.org/10.1093/imrn/rnm057).

None of these conclusions asserts:

1. that a variety satisfying quotient-dimension lower bounds is itself a
   subgroup coset;
2. that it possesses a positive-dimensional atypical component;
3. that \([q]\mathcal B_\lambda=\mathcal B_\lambda\), or even that a
   selected point has a second rational power in \(\mathcal B_\lambda\);
4. that an isolated transcendental exponential point lies in a
   positive-dimensional anomalous component.

The rank-\((n-1)\) quotient is especially misleading.  A generic fibre is
zero-dimensional.  Its intersection with a codimension-\((n-1)\) coset is
a point.  In the dimension convention without truncating expected
dimension at zero, that point has excess one, but weak CIT merely places
the point inside a translate of one subgroup from a finite list.  Every
point lies in its translate of every subgroup, so this gives no recurrence.
In the BMZ positive-dimensional anomalous-locus convention, the point is
not an anomalous subvariety at all.

## 6. Explicit free counterexample in the first nontrivial arity

In \(\mathbf G_m^3\), take the rational curve

\[
                         C:t\longmapsto(t,t+1,t+2),     \tag{6.1}
\]

on the open set excluding \(0,-1,-2\).  It has dimension \(1=n-2\).

### All proper-frame ranks

The divisor of the character

\[
                         t^{m_1}(t+1)^{m_2}(t+2)^{m_3} \tag{6.2}
\]

has valuations

\[
                         (m_1,m_2,m_3,-m_1-m_2-m_3)    \tag{6.3}
\]

at \(0,-1,-2,\infty\).  It is constant only when \(m=0\).  Hence \(C\) is
multiplicatively free.

For rank \(k=1\), the required lower bound is zero.  For any rank-two
matrix \(M\), if \(\pi_M(C)\) had dimension zero, both independent row
characters would be constant, contradicting (6.3).  Therefore

\[
                         \dim\pi_M(C)=1=k-1.            \tag{6.4}
\]

So every inequality (1.3) holds.

### Trivial stabilizer and no power invariance

If \(gC=C\), comparison of

\[
 g_2(t+1)=g_1t+1,\qquad
 g_3(t+2)=g_1t+2                               \tag{6.5}
\]

forces \(g_1=g_2=g_3=1\).  Thus the stabilizer is trivial.

For every integer \(m\ge2\), the image \([m]C\) cannot equal \(C\), because
the identity \(Y_2-Y_1=1\) on \(C\) would require

\[
                         (t+1)^m-t^m=1,                 \tag{6.6}
\]

which is a nonconstant polynomial.  Negative powers fail similarly after
clearing denominators.  Thus \(C\) is free, satisfies all proper-frame
projection ranks, has trivial stabilizer, is not a torus coset, and has no
nontrivial integral power recurrence.

It is not asserted to arise from a Schanuel counterexample.  Its role is
exact: it disproves every proposed implication using only the all-rank
projection inequalities, freeness, stabilizer triviality, and weak CIT.

In every \(n\ge3\), the same logical boundary is generic.  In a sufficiently
large projective parameter space of codimension-two torus subvarieties,
for each fixed integer matrix \(M\) the condition

\[
             \dim\pi_M(B)=\min(n-2,\operatorname {rank}M)       \tag{6.7}
\]

is a nonempty open condition.  Containment in a proper coset, a nontrivial
stabilizer, and invariance under a fixed nontrivial power map are proper
closed conditions.  There are countably many integer matrices and power
maps, so over \(\mathbf C\) a very general member simultaneously has
maximal projection ranks, is free with trivial stabilizer, and has no power
invariance.  In particular it satisfies (1.3) with room to spare for
\(k\le n-2\) and with equality for \(k=n-1\).

## 7. Strongest surviving exceptional-intersection target

Weak CIT becomes useful only after one independently constructs a
positive-dimensional atypical component involving the selected anchored
point.  A sufficient new theorem would have to add an exponential-specific
hypothesis and conclude one of:

1. a positive-dimensional component through \(b\) of
   \(\mathcal B_\lambda\cap b^qH\) for a fixed proper subgroup \(H\);
2. invariance of \(\mathcal B_\lambda\) under a nontrivial isogeny;
3. infinitely many \(q\to1\) with \(b^q\in\mathcal B_\lambda\).

Once such an input exists, weak CIT can restrict its subgroup direction,
and Note 1608's exponential-polynomial anti-recurrence can give a
contradiction.  The all-rank bound (1.3), even together with ordinary
freeness, does not manufacture that input.

The checker tools/check-all-rank-relative-toric-matroid.py verifies the
rank inequalities, the character-lattice obstruction to a codimension-two
coset, and the complete divisor, stabilizer, projection, and power ledgers
for the explicit curve.
