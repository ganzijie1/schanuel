"""Explicit Newton-Pade kernels and differential receiver quotients.

This constructs only the small adjacent-edge map, not the full selector.
The current color is 1 with modes 0,1 and the receiver color is 0 with
modes 2,3.  Jets are ordinary (not divided), matching the raw selector.
"""

from math import comb, factorial

import sympy as sp

def differences_at_zero(values: list[sp.Rational]) -> list[sp.Rational]:
    row = list(values)
    result = []
    while row:
        result.append(row[0])
        row = [row[i+1]-row[i] for i in range(len(row)-1)]
    return result


def selector_block(A: int, q: int, color: int, modes: tuple[int, int], base=2):
    rows=(A+q+1)*(A+1)
    cols=2*(q+1)*(A+1)
    M=sp.zeros(rows,cols)
    for pair,mode in enumerate(modes):
        for a in range(q+1):
            for k in range(A+1):
                col=(pair*(q+1)+a)*(A+1)+k
                for s in range(A+1):
                    t=a+s
                    if t>A+q:
                        continue
                    for r in range(s,A+1):
                        if r-s<=k:
                            falling=factorial(k)//factorial(k-r+s)
                            M[t*(A+1)+r,col]=(
                                base**(color*mode)*comb(r,s)*mode**s
                                *falling*color**(k-r+s)
                            )
    return M


def explicit_kernel(A: int, base=2) -> sp.Matrix:
    base = sp.sympify(base)
    q = A//2
    width = 2*(q+1)*(A+1)
    columns = []
    x = sp.symbols("x")
    for d in range(0, A+1):
        L = A-d
        n = min(q, L)
        dimension = max(0, 2*(n+1)-(L+1))
        if not dimension:
            continue
        zero_factor = sp.prod(x-r for r in range(n+1, L+1))
        for h in range(dimension):
            F = sp.Poly(zero_factor * sp.prod(x-r for r in range(h)), x)
            values = [F.eval(i) for i in range(n+1)]
            qb = differences_at_zero(values)
            pb = [-value for value in values]
            vector = sp.zeros(width, 1)
            for pair, coeffs, scale in ((0, pb, sp.Integer(1)), (1, qb, 1/base)):
                for b, coefficient in enumerate(coeffs):
                    # U^b (X-1)^(d+b), expanded in the global X basis.
                    for k in range(d+b+1):
                        value = (
                            scale * coefficient / factorial(b)
                            * comb(d+b, k) * (-1)**(d+b-k)
                        )
                        index = (pair*(q+1)+b)*(A+1)+k
                        vector[index] += value
            columns.append(vector)
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(width, 0)


def quotient_rows(A: int, delta: int) -> sp.Matrix:
    q=A//2
    n=q-delta
    z=sp.symbols("z")
    polynomial=sp.Poly((z-2)**(n+1)*(z-3)**(n+1),z)
    coeff=[polynomial.nth(k) for k in range(2*n+3)]
    height=A+1-2*(n+1)
    W=sp.zeros(height,A+1)
    for s in range(height):
        for k,value in enumerate(coeff):
            W[s,s+k]=value
    return W


def edge_matrix(A:int, base=2):
    q=A//2
    K=explicit_kernel(A,base)
    D=selector_block(A,q,1,(0,1),base)
    assert D*K==sp.zeros(D.rows,K.cols)
    B=selector_block(A,q,0,(0,1),base)
    pieces=[]
    labels=[]
    for delta in range(1,q+1):
        rows=[(r+delta)*(A+1)+r for r in range(A+1)]
        W=quotient_rows(A,delta)
        pieces.append(W*B[rows,:]*K)
        labels.extend((delta,s) for s in range(W.rows))
    M=sp.Matrix.vstack(*pieces) if pieces else sp.zeros(0,K.cols)
    row_basis=(M.T).rref()[1]
    col_basis=M.rref()[1]
    square=M.extract(row_basis,col_basis)
    result={
        "A":A,"q":q,"kernel_dim":K.cols,"edge_shape":M.shape,
        "rank":M.rank(),"row_basis":[labels[i] for i in row_basis],
        "determinant":sp.factor(square.det()) if square.rows else 1,
    }
    print(result,flush=True)
    return result


if __name__=="__main__":
    for A in range(2,10):
        edge_matrix(A)
