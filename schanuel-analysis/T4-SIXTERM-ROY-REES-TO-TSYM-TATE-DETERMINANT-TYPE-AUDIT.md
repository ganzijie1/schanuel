# T4 six-term Roy/Rees to `TSym` Tate determinant type audit

## Scope

This note audits only the type of the proposed comparison

\[
  \text{Roy/Rees Wronskian determinant}
  \quad\rightsquigarrow\quad
  \det\!\left(\operatorname{TSym}^h H^1(E,\mathbf Z)(2)\right).
\]

It does not assert a Schanuel consequence, a regulator formula, or an adelic
lower bound.  Its purpose is to identify the first datum that is still absent
before the complex Wronskian can be treated as a section of the elliptic Tate
determinant line.

Put

\[
  H=h+1,\qquad e_h=\frac{h(h+1)}2,\qquad m_h=3e_h.
\]

## 1. The two line objects

### 1.1 Roy/Rees coefficient line

Let

\[
 A_N=\mathbf Z[V][\Delta_N^{-1}]
\]

denote a localization large enough to contain the denominators of the chosen
relation presentation, collar splitting, monic reductions, and Rees chart.
The precise factor `Delta_N` depends on that presentation; enlarging it does
not change the following type statement.  The raw/collar module has rank
`H`, and its top exterior power is an invertible `A_N`-module

\[
  \mathcal L_{RR,N}=\det_{A_N}(Q_{RR,N}).
\]

After choosing the ordered raw/collar bases used in the existing audit, this
line is based:

\[
  \mathcal L_{RR,N}=A_N\,\omega_{RR,N}.
\]

For `q=D^aP`, the literal Rees-chart calculation gives the section

\[
 s_{RR,N}(P)
 =d_N(V;P)\,\omega_{RR,N},
\]

where

\[
 d_N(V;P)=\det(G_{\rm Rees})
            \left(\prod_{j=0}^{H-1}j!\right)
            q(V,3)^H\in A_N.
\]

Thus the result currently proved is a nonzero section of a line over
`Spec(A_N)`.  Over the generic point it is a one-dimensional
`Q(V)`-space.  It is not thereby a one-dimensional `Q`-space: restriction
of scalars from `Q(V)` has infinite `Q`-dimension.

The construction supplies no Galois action, Hodge realization, Tate twist,
or collection of integral lattices at the finite places.  With only the
emitted data, its realization type is therefore the untwisted coefficient
line `A_N(0)`.

### 1.2 Elliptic symmetric-power determinant line

Let

\[
 V_\eta=H^1(E,\mathbf Z)(2).
\]

It has rank `2`, weight `-3`, and a perfect determinant pairing

\[
 \det(V_\eta)\simeq\mathbf Z(3).
\]

Since `TSym^h(V_eta)` has rank `H`, the usual symmetric-power determinant
identity gives

\[
 \Lambda_h
 :=\det\!\left(\operatorname{TSym}^h V_\eta\right)
 \simeq(\det V_\eta)^{e_h}
 \simeq\mathbf Z(m_h),
 \qquad m_h=\frac{3h(h+1)}2.
\]

This is a genuine Tate line: its rational realization is `Q(m_h)`, its
integral realization is `Z(m_h)`, and its Betti/de Rham, Hodge, Galois, and
finite-place structures are part of the object.  Its Hodge weight is

\[
 -2m_h=-3hH,
\]

which also equals the determinant weight of a rank-`H`, weight-`-3h`
symmetric power.

## 2. Ranks and scaling weights do not produce a comparison

Both determinant modules have rank one after taking top exterior powers, but
rank one is not a canonical identification.

Two different scaling actions must also be kept separate.

1. Polynomial scaling: every Roy column is linear in `P`, so

   \[
     s_{RR,N}(cP)=c^H s_{RR,N}(P).
   \]

2. Representation scaling: the scalar map `c I_2` acts on
   `TSym^h(V_eta)` by `c^h`, hence on its determinant by

   \[
     c^{hH}=c^{2e_h}.
   \]

The first changes a selected Wronskian section; the second is the determinant
character of a rank-two representation.  They are not actions of the same
group on the same source.  A future comparison may send the varying Roy
section to a varying coordinate in the fixed Tate line with polynomial
weight `H`; no such target section has yet been constructed.

For a diagonal rank-two map with eigenvalues `a,b`, the exact determinant
character is

\[
 \det(\operatorname{TSym}^h\operatorname{diag}(a,b))
 =(ab)^{e_h}.
\]

This identity explains the Tate exponent but does not attach the Roy line to
the elliptic representation.

## 3. Specialization is where the adelic interpretation first fails

The analytic evaluation used by the Roy construction is

\[
 \iota_\infty:A_N\longrightarrow\mathbf C,
 \qquad V\longmapsto\log 3,
\]

provided the inverted factors do not vanish.  It produces the complex scalar
`d_N(log 3;P)` and hence a complex trivialization of the base-changed
coefficient line.

It does not produce a rational or number-field section.  The number
`log 3` is transcendental: if it were nonzero algebraic, Lindemann's theorem
would make `exp(log 3)=3` transcendental.  Consequently `iota_infty` does not
factor through a number field.  There is no single algebraic specialization

\[
 \sigma:A_N\longrightarrow\mathcal O_K
\]

whose archimedean embedding is this evaluation and whose finite completions
would define the required local lattices and norms.  Choosing unrelated
`p`-adic logarithms of `3` does not repair this: they are not embeddings of
one global algebraic element and do not supply a product-formula record.

An algebraic choice `V=v_0` can give a valid algebraic specialization when
the denominators are nonzero, but it is not the Roy analytic point
`V=log 3`.

There is also no canonical `Q`-line hidden in a nonzero polynomial span.  In
the localization where `V` is a unit, `omega` and `V omega` are equally good
generators of the same `Q(V)`-line.  After analytic evaluation their proposed
`Q`-spans are `Q` and `Q log 3`, which are distinct.  A choice of polynomial
generator therefore cannot stand in for the adelic Tate lattice.

## 4. Earliest no-go for a canonical or based comparison

At the level of plain complex vector spaces, any two one-dimensional spaces
become isomorphic after choosing nonzero generators.  That is only an
arbitrary complex trivialization.

At the rational realization level the currently emitted Roy/Rees object is
untwisted, while

\[
 \Lambda_h\otimes\mathbf Q\simeq\mathbf Q(m_h).
\]

For `h>0`, `m_h>0`, so there is no nonzero morphism

\[
 \mathbf Q(0)\longrightarrow\mathbf Q(m_h)
\]

in pure Hodge structures (their weights differ), and likewise no isomorphism
of the corresponding Galois characters.  A complex period factor such as
`(2 pi i)^m_h` can compare chosen realizations only after extension to
`C`; it is not a rational, integral, or adelic based isomorphism.

This is the earliest type-level no-go.  It occurs before the later `I_21`, bad
intersection, or finite-prime norm corrections.  Merely declaring the
coefficient line to be Tate-twisted would rename it but would not construct
the missing geometric realization or comparison maps.

The existing eta principal-symbol map is not yet a remedy.  It maps a
geometric filtered tangent/symmetric-power source into `TSym^h(V_eta)`, but
the current records contain no pre-exterior map from the Roy/Rees coefficient
bundle to that geometric source, and no morphism from `Spec(A_N)` to the
elliptic owner base identifying the residual variable `V` with an algebraic
geometric parameter.

## 5. Exact missing comparison record

A successful attachment must be supplied before taking determinants.  One
adequate record would contain:

1. a geometric/algebraic base map from the Roy/Rees coefficient scheme to
   the eta/elliptic owner, or a specified algebraic fiber over a number field;
2. a based rank-`H` map from the Roy/Rees raw/collar bundle to the geometric
   source of the eta principal symbol;
3. an exterior-power identification

   \[
     \Psi_N:\mathcal L_{RR,N}\longrightarrow
             A_N\otimes_\mathbf Z\Lambda_h
   \]

   carrying the correct Tate twist rather than only an underlying-module
   isomorphism;
4. a rational section `s_h` of `Lambda_h` whose Betti/de Rham comparison has
   archimedean coordinate `d_N(log 3;P)` with every period and factorial
   convention explicit;
5. compatible integral lattices and norms at every finite place, followed by
   the `I_21`, bad-intersection, and mixed-place correction terms.

No such record or commuting diagram is present in the audited artifacts.
Therefore the current Wronskian is a valid nonzero coefficient-ring section
and a valid complex analytic scalar after evaluation, but not yet a rational
adelic section of `Z(m_h)`.

## 6. Verdict

**No canonical or based Roy/Rees-to-`TSym` Tate determinant comparison is
currently available.**  The first obstruction is not determinant
nonvanishing.  It is the absence of an algebraic base/pre-exterior map and of
a realization carrying the Tate twist.  The transcendental specialization
`V=log 3` then prevents the coefficient-ring section from directly supplying
one global rational line with compatible finite-place lattices.

The attached checker verifies the numerical rank, determinant-character,
weight, polynomial-scaling, and generator-ambiguity identities used in this
audit.  It does not manufacture the missing geometric map.

