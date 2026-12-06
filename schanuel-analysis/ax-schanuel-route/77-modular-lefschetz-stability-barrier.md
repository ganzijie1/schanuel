# The modular/Lefschetz stability barrier

## 1. The tempting shortcut

The common-weight lift of note 61 and the binary-form decomposition of note
59 suggest a strong-Lefschetz shortcut.  Write the centered finite source as

```text
S_L=span r^i u^(L-j) X^U Y^V,
0<=i,j<=L,       0<=U,V<=2L.                      (1.1)
```

At the last nonsaturated jet order let `R_L` be the row space of the radial
jet matrix in `S_L^*`.  If `R_L` were stable under the duals of multiplication
by `r,u,X,Y`, then the terminal quotient could be studied as a module over the
monomial complete intersection.  Strong Lefschetz and its `sl_2` strings
would then be available directly.

This necessary stability fails maximally.

## 2. Exact finite-field certificate

For a truncated multiplication `M` on `S_L`, its dual action on a row `f` is

```text
(M^*f)(c)=f(Mc).                                  (2.1)
```

The checker

```text
tools/check-logproduct-source-module-stability.py
```

computes the rank of `R_L+M^*R_L` over `F_1000003`.  At the last jet order
before the verified saturation point it gives

```text
L   dim S_L   rank R_L   codim   gains for r,u,X,Y   gain for r+u+X+Y
1      36        27        9          9,9,3,3                  7
2     225       208       17         17,17,17,17              17
3     784       761       23         23,23,23,23              23.        (2.2)
```

The augmented matrices are reductions of characteristic-zero rational
matrices whose denominators are prime to `1000003`.  A full-rank minor in
(2.2) is therefore a characteristic-zero full-rank certificate.  Combined
with the explicit rational boundary relations giving the displayed
codimensions, (2.2) proves the following statement for `L=1,2,3`.

### THEOREM 2.1 -- TERMINAL ROW SPACE IS NOT A SOURCE MODULE

The terminal row space `R_L` is not stable under any of the four natural
source multiplications.  For `L=2,3`, every one of their dual actions, and
also the dual of the standard Lefschetz sum, generates the whole dual space
together with `R_L`.

Thus the terminal quotient is not a module over the finite source algebra.
Its Hamiltonian weight strings do not arise from the ordinary Lefschetz
action on that quotient.

## 3. Consequence for modular forms

### BARRIER 3.1 -- ORDINARY LEFSCHETZ DOES NOT PROVE THE ANCHOR

The strong-Lefschetz theorem for monomial complete intersections cannot be
applied directly to prove terminal anchor survival.  The prerequisite module
structure is absent, even in the first nontrivial degrees.

This does not invalidate the modular lift of note 61.  It distinguishes two
different uses of modular structure:

```text
source multiplication / ordinary Lefschetz       -> ruled out here,
covariant differentiation / Rankin--Cohen complex -> still open.       (3.1)
```

Rankin--Cohen operators act on weights and jets, not by the four source
multiplications tested above.  A viable modular construction must therefore
intertwine the Weyl pair

```text
Q=P(D),       X=zP'(D)^(-1),       [Q,X]=1         (3.2)
```

with modular covariant differentiation, while preserving the finite cusp-jet
quotient and the Macaulay anchor pairing.

## 4. Corrected modular target

### TARGET COVARIANT-RC-CHAIN-MAP

Construct a filtered complex of vector-valued modular or quasimodular forms
and a chain map to the boundary complex such that:

1. modulo `q^B`, its basis map is the unitriangular lift
   `q^v -> Delta^v E_4^(3(B-v))`;
2. its covariant lowering and raising maps induce `Q` and `X`, including all
   lower Appell corrections;
3. its associated graded is the even/odd Rankin--Cohen transvectant complex;
4. its Fourier tails are filtered-null-homotopic, rather than merely small;
5. cusp residue duality maps to the rational anchor functional.

Only after these five properties are proved may the valence formula or a
Nesterenko--Fonseca norm estimate be imported.  Ordinary modular special-value
theorems still do not isolate `log(2)log(3)`, because the parameters
`i log(2)/(2 pi)` and `i log(3)/(2 pi)` are non-CM and not known to be
Hecke-related.

## 5. Verdict

Modular forms remain useful in two sharply delimited roles:

```text
integral common-weight globalization of cusp jets,
covariant sl_2 organization of the boundary differential.              (5.1)
```

They do not supply a direct Lefschetz proof of the terminal anchor.  The
next modular calculation should construct the covariant chain map in the
smallest `b=1` block and verify that its infinite Fourier tail is an explicit
filtered homotopy; testing more source-multiplication identities cannot close
the gap exposed by (2.2).
