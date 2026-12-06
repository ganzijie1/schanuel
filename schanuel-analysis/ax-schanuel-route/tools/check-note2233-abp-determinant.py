import sympy as sp


def bordered_path_determinant(adjacency, source, sink):
    size = adjacency.rows
    identity = sp.eye(size) - adjacency
    et = sp.zeros(size, 1)
    es = sp.zeros(1, size)
    et[sink, 0] = 1
    es[0, source] = 1
    return identity.row_join(et).col_join(es.row_join(sp.zeros(1, 1))).det()


x, y, z = sp.symbols("x y z")
# Paths 0->3 and 0->1->3 have weights z and x*y.
adj = sp.zeros(4)
adj[0, 1] = x
adj[1, 3] = y
adj[0, 3] = z
assert sp.expand(bordered_path_determinant(adj, 0, 3) + z + x * y) == 0


def log_kernel_abp(n):
    """Width-two layered ABP for sum a_j D^j V^(n-j)."""
    D, V = sp.symbols("D V")
    if n == 1:
        adjacency = sp.zeros(2)
        adjacency[0, 1] = D
        return adjacency, 0, 1, D, V

    # nodes: source, A_1, then A_l,B_l for 2<=l<=n, sink
    source = 0
    a_nodes = {1: 1}
    b_nodes = {}
    next_node = 2
    for layer in range(2, n + 1):
        a_nodes[layer] = next_node
        b_nodes[layer] = next_node + 1
        next_node += 2
    sink = next_node
    adjacency = sp.zeros(sink + 1)
    adjacency[source, a_nodes[1]] = D
    for layer in range(2, n + 1):
        adjacency[a_nodes[layer - 1], a_nodes[layer]] = D
        coeff = sp.Rational((-1) ** layer, layer - 1)
        adjacency[a_nodes[layer - 1], b_nodes[layer]] = coeff * V
        if layer > 2:
            adjacency[b_nodes[layer - 1], b_nodes[layer]] = V
    adjacency[a_nodes[n], sink] = sp.Rational((-1) ** (n + 1), n)
    adjacency[b_nodes[n], sink] = 1
    return adjacency, source, sink, D, V


for n in range(1, 7):
    adjacency, source, sink, D, V = log_kernel_abp(n)
    det = sp.expand(bordered_path_determinant(adjacency, source, sink))
    expected = sum(sp.Rational((-1) ** (j + 1), j) * D**j * V ** (n - j) for j in range(1, n + 1))
    assert sp.expand(det + expected) == 0

print("note2233 linear-size ABP and exact bordered determinant sign verified")
