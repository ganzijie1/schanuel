# The ideal-valued receiver needs a filtered global section before product formula

## Status

- THEOREM: the ideal-valued receiver E_(L,T)=A/(D_T I_L) and its quotient
  metric do not by themselves produce a nonzero algebraic number to which
  the product formula applies.
- THEOREM: a product-formula contradiction requires a nonzero filtered global
  section whose finite component lies in the high quotient and whose complex
  component is represented by the Padé-small Plücker packet.
- REDUCTION: the remaining global chain-map problem is equivalently the
  construction of this section, or of a determinant-line map carrying it.
- CONSEQUENCE: abstract Fitting length, even with the correct Cartan metric,
  is insufficient without a filtered section/nonzero determinant certificate.

## 1. Why a quotient module is not a scalar

The receiver has an exact filtration

  0 -> J_T/(D_T I_L) -> E_(L,T) -> A/J_T -> 0.

Its determinant ideal is D_T I_L, but E_(L,T) is a torsion module, not a
distinguished nonzero element of a number field. A length or Fitting ideal
can be large at a finite place while all global principal generators obey
the ordinary product formula with equality.

Thus the formal receiver of Note 884 cannot be substituted directly into a
Liouville/product-formula argument.

## 2. Required filtered section

Let M_(L,T) be the determinant line of the proposed global filtered complex.
A valid arithmetic certificate consists of

  s_(L,T) in H^0(M_(L,T))

such that:

1. s_(L,T) is nonzero in the generic fibre;
2. at the selected finite place, its image in the high quotient has
   valuation at least 2T/3 log(q)+O(L log L);
3. at every complex embedding, its image is represented by a Plücker
   generator or controlled linear combination with norm at most
   exp(T/2 log(q)+O(L log L));
4. all other embeddings and finite places contribute only O(L log L); and
5. the transition from the filtered section to the determinant line has
   bounded angle, so it does not reintroduce the source-kernel height T log q.

Under these conditions the product formula gives the strict degree
inequality

  (2/3-1/2)T log(q)-O(L log L)>0,

which is impossible for a nonzero global section.

## 3. Relation to the current construction

The explicit pushout of Note 884 supplies the determinant line and the
filtered quotient. Note 885 identifies the complex residual class modulo
I_L, and Note 887 supplies the quotient metric. What is not yet supplied is
the actual section s_(L,T) satisfying conditions 1--3 simultaneously.

Taking one arbitrary Plücker generator gives condition 3 but not condition
2: its finite valuation need not contain the high Airy divisor. Taking a
Smith generator gives condition 2 but generally destroys condition 3 and
has source height T log q. The section must be produced by the filtered
chain map itself, not selected after the two realizations are separated.

## 4. Exact next target

Construct a determinant-line morphism

  det(FIL-COMP_(L,T)) -> det(E_(L,T))

whose image of the canonical Padé boundary section is s_(L,T), and verify
the five conditions above. Equivalently, construct one global filtered
minor with:

- cross-Fitting support I_L;
- first finite divisor J_T;
- high quotient divisor D_T/J_T; and
- the unit endpoint Yoneda entry.

This is the final non-formal arithmetic input before the Ax--Schanuel
residual-arc contradiction. 

