# Note 2238. Pivot-reservoir replacement gives the exact coupled relation ratio

**Status correction.**  The replacement identity is exact, but a fixed
scalar relation packet supplies only \(O(M_H)\) total gain.  Note 2242
shows that the same reservoir identity must be applied to width-\(H\)
Catalan/Hankel packets with quadratic gain; it is not by itself the final
amplifier.

## 1. The common factor that must be paid only once

With the notation of Note 2232,

\[
 \mathcal R_{\mathbf N}
 =P^{\rm h}(|A|\Omega,T_1,\ldots,T_n),
 \qquad \Omega=\prod_iV_i^{N_i}.                   \tag{1.1}
\]

Homogeneity gives the exact normalized identity

\[
 \frac{\mathcal R_{\mathbf N}}{(|A|\Omega)^d}
 =P\left(-\frac{G_{N_1}(x_1-1)}{|A|},\ldots,
         -\frac{G_{N_n}(x_n-1)}{|A|}\right).        \tag{1.2}
\]

A block-diagonal product of an independent reference determinant and
\(\mathcal R_{\mathbf N}\) pays the large factor \(\Omega^d\) twice in
the all-place ledger and cannot express (1.2). The correct construction
must replace, rather than adjoin, the corresponding pivots.

## 2. Abstract pivot-reservoir lemma

Suppose an explicitly triangularized algebraic frame has determinant

\[
 \Delta_H^{\rm base}=C_H(|A|\Omega)^d,              \tag{2.1}
\]

where the displayed monomial is the product of declared diagonal pivots
and \(C_H\ne0\) is the determinant of the complementary frame. Replace
those declared pivot rows and columns by the bordered ABP matrix of Note
2233 for \(\mathcal R_{\mathbf N}\), leaving the complementary triangular
block unchanged. After the fixed row/column ordering is declared, the
new determinant is

\[
 \Delta_H^{\rm rel}=\pm C_H\mathcal R_{\mathbf N}. \tag{2.2}
\]

Consequently

\[
 \boxed{
 \frac{\Delta_H^{\rm rel}}{\Delta_H^{\rm base}}
 =\pm P\left(-\frac{G_{N_1}(x_1-1)}{|A|},\ldots,
             -\frac{G_{N_n}(x_n-1)}{|A|}\right).}  \tag{2.3}
\]

The center monomials, binomial pivots and \(V_i^{N_i d}\) reservoir are
shared. The pathwise lcm of Note 2235 is the only new truncation
denominator. This is the algebraic meaning of a coupled relation packet.

Nonvanishing follows from three already proved facts: \(C_H\ne0\) by the
Ferrers frame of Note 2237, \(\mathcal R_{\mathbf N}\ne0\) by Cartesian
selection in Note 2232, and the ABP determinant has the exact sign of
Note 2233.

## 3. Reservoir multiplicity and density

Each relation circuit requires only a fixed number
\(O_P(\sum_iN_i)\) of pivot copies after \(\mathbf N\) is fixed. The
positive-density diagonal slice of Note 2236 can be divided into packets
of this fixed size. Hence (2.3) can be replicated

\[
 \delta_{P,\mathbf N}M_H+o(M_H),qquad
 \delta_{P,\mathbf N}>0,                            \tag{3.1}
\]

times. Although \(\delta_{P,\mathbf N}\) may be small, it is independent
of \(H\). The resulting relation contribution has the full exponential
scale in the determinant size.

## 4. The precise unresolved equivariance

For one embedding and its adapted tuple relation \((e,A)\), Notes
2231--2237 provide the pivots in (2.1). At another embedding the adapted
edge direction and \(A\) may differ. The global algebraic determinant
cannot be rebuilt separately at each embedding.

The remaining **equivariant reservoir gluing (ERG)** theorem must show
that one algebraic compound frame admits, after every embedding, an
integral change of center-row basis with controlled determinant such
that:

1. a positive-density set of its declared pivot reservoirs becomes the
   adapted \((|A|\Omega)^d\) blocks;
2. the same transformed rows carry the corresponding ABP relation
   coordinates;
3. the complementary determinant \(C_H\) retains the uniform labelled-
   collision estimate;
4. the basis-change Smith content is \(o(M_HH)\), or is bounded by an
   explicit constant already paid in the final ledger.

Proposition 10.4 permits an embedding-dependent label map, and Lemma 12.2
is uniform in the selected minor. ERG is the additional functoriality
needed to apply those facts to the pivot replacement itself.

## 5. Verification

Run `python tools/check-note2238-pivot-reservoir.py`.
