"""Compute the exact Krawtchouk terminal parity quotas."""

from __future__ import annotations

import argparse


def terminal_data(degree: int):
    block = 2 * degree + 1
    source_dimension = ((degree + 1) * block) ** 2
    rank = 0
    jets = 0
    while True:
        relation_block = jets // block
        deficit = 3 * relation_block + relation_block % 2
        increment = block + 2 * jets - deficit
        if rank + increment >= source_dimension:
            break
        rank += increment
        jets += 1

    trace_image = 0
    for order in range(jets):
        relation_block = order // block
        depth = (3 * relation_block + 1) // 2
        left = -degree - order + depth
        right = degree + order - depth
        trace_image += sum(1 if exponent % 2 == 0 else -1 for exponent in range(left, right + 1))

    gap = source_dimension - rank
    trace_source = 1 if degree % 2 == 0 else 0
    trace_kernel = trace_source - trace_image
    assert (gap + trace_kernel) % 2 == 0
    even = (gap + trace_kernel) // 2
    odd = (gap - trace_kernel) // 2
    terminal_block = jets // block
    terminal_depth = (3 * terminal_block + 1) // 2
    terminal_left = -degree - jets + terminal_depth
    return {
        "degree": degree,
        "jets": jets,
        "old_rank": rank,
        "gap": gap,
        "trace_image": trace_image,
        "trace_kernel": trace_kernel,
        "even_quota": even,
        "odd_quota": odd,
        "terminal_left": terminal_left,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(1, 13)))
    args = parser.parse_args()
    for degree in args.degrees:
        print(terminal_data(degree), flush=True)


if __name__ == "__main__":
    main()
