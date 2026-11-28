"""Smith exponent of the two-node, one-color Ferrers generator."""

from flint import fmpz_mat

from t3_primitive_selector_index import h_coeff


def ferrers_matrix(A, q, j=0, nodes=2):
    rows = [(r, t) for r in range(A + 1) for t in range(q + r + 1)]
    cols = [(m, k, h) for m in range(nodes) for k in range(A + 1) for h in range(q + 1)]
    data = []
    for r, t in rows:
        data.append([h_coeff(A, 0, m, k, j, r, t - h) for m, k, h in cols])
    return fmpz_mat(data)


if __name__ == "__main__":
    for A in range(1, 7):
        q = max(1, A // 2)
        for nodes in range(2, A + 2):
            M = ferrers_matrix(A, q, nodes=nodes)
            S = M.snf()
            diag = [abs(int(S[i, i])) for i in range(min(S.nrows(), S.ncols())) if S[i, i]]
            if len(diag) == M.nrows():
                print(dict(A=A, q=q, nodes=nodes, shape=(M.nrows(), M.ncols()), exponent=diag[-1]))
                break
