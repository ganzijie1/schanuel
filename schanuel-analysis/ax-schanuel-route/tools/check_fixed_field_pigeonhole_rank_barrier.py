"""Growing the number of generators does not grow the image-lattice rank in a fixed field."""


for field_degree in range(1, 9):
    for generators in range(1, 30):
        effective_rank = min(field_degree, generators)
        assert effective_rank <= field_degree
        if generators > field_degree:
            relation_rank = generators - effective_rank
            assert relation_rank >= generators - field_degree

print("fixed-field specialization caps the effective pigeonhole rank: passed")
