# Principal parts intrinsify the vanishing locus, not the moving scalar

## 1. The intrinsic positive statement

Let `G` be the ambient algebraic group over the number field `K`, let `V`
be the clean minimal locus, and let

\[
\Delta:V\longrightarrow V\times G,qquad q\longmapsto(q,q)             \tag{1.1}
\]

be the graph diagonal.  The logarithmic distribution acts only on the
second factor.  On its clean locus there is an intrinsic leafwise
principal-parts map

\[
j^{T-1}_{\mathscr D}:\mathcal O_{V\times G}longrightarrow
\mathcal P^{T-1}_{\mathscr D,\Delta},                                  \tag{1.2}
\]

whose local coordinates are

\[
F\longmapsto\bigl((D_x^\alpha F)|_\Delta\bigr)_{|\alpha|<T}.            \tag{1.3}
\]

Therefore

\[
\mathcal Z_T:=\ker j^{T-1}_{\mathscr D}                                \tag{1.4}
\]

is a `K`-defined coherent ideal sheaf, independent of equations for `V`.
The joint auxiliary of Notes 1379--1380 is, after shrinking and clearing
denominators, a `K`-defined local section

\[
H(q,x)\in\Gamma(U\times G,\mathcal Z_T).                               \tag{1.5}
\]

Thus the answer is positive for the **joint function and its vanishing
condition**.  It is not merely a collection of unrelated complex fibre
functions.

## 2. What Rees and Koszul constructions make intrinsic

Let `I` be the ideal of `V` in `G`.  The Rees algebra

\[
\mathcal R(I)=\bigoplus_{d\ge0}I^dt^d                                 \tag{2.1}

\]

and, for a regular embedding, its associated graded algebra

\[
\operatorname {gr}_I\mathcal O_G\simeq
\operatorname {Sym}_{\mathcal O_V}(I/I^2)                              \tag{2.2}
\]

are intrinsic and defined over `K`.  Formula (2.2) supplies the intrinsic
rank

\[
\operatorname {rk}\operatorname {Sym}^{\le D}(I/I^2)
 ={D+n+1\choose n+1}                                                    \tag{2.3}
\]

behind the column count of Note 1379.  The Koszul complex of a local
regular sequence resolves the same immersion, and different regular
sequences give isomorphic complexes in the derived category.

The full map (1.2), its coherent kernel ideal, and finite truncations formed
directly from `O_G/I^T` have intrinsic kernel, image, Fitting, and
determinant sheaves.  The Rees algebra intrinsically records their normal
associated graded pieces and the rank (2.3).  It does **not**, without a
splitting, define a map from the finite bundle
`Sym^(<=D)(I/I^2)` to all leaf jets of order `<T`.  Consequently the
projective Pluecker point of the particular finite matrix in Note 1379 is
still presentation-dependent, exactly as the second-jet counterexample of
Note 1382 shows.  What is intrinsic is the full principal-parts vanishing
locus and determinant data of genuinely intrinsic finite quotients.

## 3. The strict negative statement

None of these constructions canonically selects a nonzero scalar section
of that kernel or determinant line.

First, (2.2) is an associated-graded identification.  There is generally no
canonical splitting of the `I`-adic filtration which lifts an element of
`Sym^{<=D}(I/I^2)` to an ambient function.  Such a splitting is precisely
the higher change-of-presentation datum missing in Note 1379.

Second, a Koszul complex is invariant only up to isomorphism.  Multiplying
a local regular generator by a unit changes its displayed differential and
its affine determinant representative.  Likewise a Pluecker representative
may be multiplied by any element of `K(V)^times`.  The line and its divisor
are intrinsic; the affine coefficients are not.

The one-dimensional model is decisive.  Put

\[
H(q,x)=x-q.                                                             \tag{3.1}
\]

It is a `Q`-defined section of the diagonal ideal and its first `x`-jet is
`1`.  On `q != 0`, the section

\[
\widetilde H(q,x)=q(x-q)                                                \tag{3.2}
\]

defines the same kernel line and the same diagonal divisor, but its first
jet is `q`.  Rees homogenization replaces these by `(x-q)t` and
`q(x-q)t`; the ambiguity remains.  The one-generator Koszul complexes are
isomorphic by the same unit.  Hence neither principal parts, Rees, nor
Koszul theory canonically chooses between the scalar jets `1` and `q`.

There is therefore no route

\[
\text{intrinsic determinant line}\Longrightarrow
\text{preferred vector in }K^N                                         \tag{3.3}
\]

without extra arithmetic normalization.

## 4. Specialization at the numerical point

Assume `p` is `K`-generic in its minimal irreducible locus `V`.  Evaluation
at `p` embeds `K(V)` into the ambient complex field.  If `K` is relatively
algebraically closed in `K(V)`, then for every rational function `g`
regular at `p`,

\[
g(p)\text{ is algebraic over }K
\quad\Longleftrightarrow\quad g\in K.                                  \tag{4.1}
\]

More generally, `K` in (4.1) is replaced by the finite constant field of
`K(V)`.  Consequently every nonconstant normalized coefficient ratio of
the Pluecker section specializes to a transcendental number.  A moving
kernel line therefore still has transcendental projective fibre
coordinates at `p`.

The first nonzero leaf derivative is a `K`-rational function

\[
g_\alpha(q)=(D_x^\alpha H)(q,q).                                       \tag{4.2}


If `g_alpha` is nonconstant, (4.1) makes `g_alpha(p)` transcendental.  If it
is a nonzero constant, it remains algebraic.  Both cases occur already in
(3.1)--(3.2): their first derivatives are respectively `1` and `q`.
Moreover unit rescaling changes one into the other.  Thus the assertion
"the first nonzero derivative is transcendental" is not intrinsic and is
false without a normalization; the assertion "it becomes algebraic" is
equally false in general.

Freezing (3.1) at a transcendental `p` gives `x-p`: the joint polynomial has
rational coefficients in `(q,x)`, while its fibre coefficient `-p` is
transcendental.  Geometrizing the family has not descended its fibre to a
polynomial over `K`.

## 5. The next viable arithmetic object

There are two useful intrinsic objects, with different roles.

The geometric object is the determinant/Fitting section of an explicitly
chosen intrinsic finite quotient of the coherent jet map (1.2), regarded
as a section of its `K`-defined determinant line.  Its divisor and
projective data are invariant and can support a zero estimate.  This does
not yet recover the binomial source of Note 1379.  One must specify both
the finite quotient and a height-controlled trivialization before turning
its value at `p` into a scalar.

For arithmetic auxiliary construction, fix instead a finite-dimensional
`K`-space `E_D` of ambient global sections together with an
`O_K`-lattice and Hermitian norms, and study the constant-coefficient map

\[
E_D\otimes_K\mathbb C
 \longrightarrow \mathcal P^{T-1}_{\mathscr D,p}.                       \tag{5.1}

\]

The feasible arithmetic datum is its exterior-power interpolation
determinant, or equivalently this homomorphism of Hermitian lattices.  An
arithmetic slope/Siegel-lemma argument may then choose a vector of the
fixed `O_K` lattice with quantitatively small jets at `p`.  Such a vector
has genuinely constant algebraic coefficients.  Exact high-order vanishing
would additionally require the common-kernel condition of Note 1380;
without it, approximate smallness plus a zero estimate is the honest target.

## 6. Verification

Run

```text
python tools/check-intrinsic-joint-auxiliary-boundary.py
```

The checker verifies the diagonal principal-part orders, the Rees/Koszul
unit ambiguity, the algebraic first jet `1`, the moving first jet `q`, and
the transcendental coefficient appearing after specialization `q=p`.
