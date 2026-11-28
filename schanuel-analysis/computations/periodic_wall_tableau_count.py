"""Counts the 2 by 2n periodic-wall tableaux by linear extensions."""

from __future__ import annotations

from functools import lru_cache

from nested_tail_flag_count import allowed_dimension, compositions


def flag_to_word(exponents: tuple[int, ...]) -> str:
    assert len(exponents) % 2 == 0
    blocks = len(exponents) // 2
    alpha = exponents[:blocks]
    beta = exponents[blocks:]
    return "".join(
        "U" + "D" * alpha[i] + "U" + "D" * beta[i]
        for i in range(blocks)
    )


def word_to_flag(word: str) -> tuple[int, ...]:
    assert word.count("U") % 2 == 0
    blocks = word.count("U") // 2
    runs = []
    position = 0
    for _ in range(2 * blocks):
        assert word[position] == "U"
        position += 1
        following = 0
        while position < len(word) and word[position] == "D":
            following += 1
            position += 1
        runs.append(following)
    assert position == len(word)
    return tuple(runs[0::2] + runs[1::2])


def interleaved_runs(exponents: tuple[int, ...]) -> list[int]:
    blocks = len(exponents) // 2
    return [
        exponents[index]
        for i in range(blocks)
        for index in (i, blocks + i)
    ]


def from_interleaved_runs(runs: list[int]) -> tuple[int, ...]:
    return tuple(runs[0::2] + runs[1::2])


def inversion_rank(exponents: tuple[int, ...]) -> int:
    runs = interleaved_runs(exponents)
    return sum(
        value * (len(runs) - index - 1)
        for index, value in enumerate(runs)
    )


def forward_exchanges(exponents: tuple[int, ...]):
    """Bubble one D right across the next U, decreasing inversion rank."""
    runs = interleaved_runs(exponents)
    for index in range(len(runs) - 1):
        if runs[index] == 0:
            continue
        target = runs.copy()
        target[index] -= 1
        target[index + 1] += 1
        result = from_interleaved_runs(target)
        if is_flag(result):
            yield result


def is_periodic_wall_word(word: str) -> bool:
    top = bottom = 0
    for letter in word:
        top += letter == "U"
        bottom += letter == "D"
        # Bottom cell b has a vertical predecessor exactly when b is odd.
        required_top = bottom if bottom % 2 else max(0, bottom - 1)
        if top < required_top:
            return False
    return top == bottom


def is_flag(exponents: tuple[int, ...]) -> bool:
    blocks = len(exponents) // 2
    if sum(exponents) != 2 * blocks:
        return False
    return all(
        sum(exponents[i + 1 : blocks])
        + sum(exponents[blocks + i + 1 :])
        >= 2 * (blocks - i - 1)
        for i in range(blocks - 1)
    )


def verify_bijection(blocks: int) -> int:
    flags = [
        exponents
        for exponents in compositions(2 * blocks, 2 * blocks)
        if is_flag(exponents)
    ]
    words = {flag_to_word(exponents) for exponents in flags}
    assert len(words) == len(flags)
    assert all(is_periodic_wall_word(word) for word in words)
    assert all(word_to_flag(flag_to_word(exponents)) == exponents for exponents in flags)
    root = (0,) * (2 * blocks - 1) + (2 * blocks,)
    for exponents in flags:
        current = exponents
        steps = 0
        while current != root:
            choices = list(forward_exchanges(current))
            assert choices
            current = min(choices, key=inversion_rank)
            steps += 1
        assert steps == inversion_rank(exponents)
    return len(flags)


def tableau_count(blocks: int) -> int:
    columns = 2 * blocks
    size = 2 * columns
    predecessors = [0] * size

    def cell(row: int, column: int) -> int:
        return row * columns + column

    for row in range(2):
        for column in range(1, columns):
            predecessors[cell(row, column)] |= 1 << cell(row, column - 1)
    # Odd columns in one-based indexing retain the vertical comparison.
    for column in range(0, columns, 2):
        predecessors[cell(1, column)] |= 1 << cell(0, column)

    @lru_cache(maxsize=None)
    def extensions(chosen: int) -> int:
        if chosen == (1 << size) - 1:
            return 1
        total = 0
        for item in range(size):
            bit = 1 << item
            if chosen & bit == 0 and predecessors[item] & ~chosen == 0:
                total += extensions(chosen | bit)
        return total

    return extensions(0)


if __name__ == "__main__":
    for blocks in range(1, 6):
        tableaux = tableau_count(blocks)
        flags = allowed_dimension(blocks - 1)
        bijective = verify_bijection(blocks)
        assert tableaux == flags == bijective
        maximum_rank = max(
            inversion_rank(exponents)
            for exponents in compositions(2 * blocks, 2 * blocks)
            if is_flag(exponents)
        )
        assert maximum_rank == 2 * blocks * blocks
        print(
            f"n={blocks} periodic-wall tableaux=flag monomials={tableaux} "
            f"max-exchange-rank={maximum_rank}"
        )
