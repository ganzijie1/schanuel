"""Exact first-step audit of the enlarged T2 central observability state.

This checker proves closure at B=5 -> 7 for the five-packet state.  It also
proves that every shorter prefix leaves hidden directions affecting the next
packet.  No all-B assertion is made.
"""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import (
    augmented_connection,
    predefect_frame,
)
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-CENTRAL-FIVE-PACKET-OBSERVABILITY-STATE.md"


def pulled_packets(B: int, count: int) -> tuple[sp.Matrix, list[sp.Matrix]]:
    """Return the stacked future central covectors pulled back to parameter B."""
    ambient = sp.eye(10)
    blocks: list[sp.Matrix] = []
    for offset in range(count):
        covectors, _ = missing_coordinate_constraints(B + 2 * offset)
        blocks.append(covectors * ambient)
        ambient = augmented_connection(B + 2 * offset) * ambient
    return sp.Matrix.vstack(*blocks), blocks


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "FIRST-STEP CLOSED; ALL-B CENTRAL NONVANISHING: OPEN",
        "rank O_5^(h)=2h",
        "five packets are minimal",
        "not an all-parameter closure theorem",
    ):
        assert anchor in text

    B = 5
    ranks = []
    for count in range(1, 7):
        observability, _ = pulled_packets(B, count)
        ranks.append(observability.rank())
    assert ranks == [2, 4, 6, 8, 10, 10]

    O5, blocks5 = pulled_packets(5, 5)
    O7, blocks7 = pulled_packets(7, 5)
    C5 = augmented_connection(5)
    assert O5.det() != 0 and O7.det() != 0

    transition = sp.simplify(O7 * C5 * O5.inv(method="DM"))
    assert transition[:8, :] == sp.zeros(8, 2).row_join(sp.eye(8))
    assert transition.rank() == 10

    # The first four packets merely shift.  The fifth new packet is an exact
    # linear combination of all ten old scalar covectors.
    O5_six, blocks5_six = pulled_packets(5, 6)
    closure_row = sp.simplify(blocks5_six[5] * O5.inv(method="DM"))
    assert transition[8:10, :] == closure_row
    assert O5_six[10:12, :] == closure_row * O5

    # Every shorter prefix has a genuine hidden fibre changing its next
    # packet.  The restricted next-packet map has its full two-row rank.
    hidden_ranks = []
    for count in range(1, 5):
        extended, prefix_blocks = pulled_packets(5, count + 1)
        prefix = extended[:2 * count, :]
        kernel = sp.Matrix.hstack(*prefix.nullspace())
        restricted = prefix_blocks[count] * kernel
        hidden_ranks.append(restricted.rank())
    assert hidden_ranks == [2, 2, 2, 2]

    # Distinguished cap-generated orbit and the exact consumer.
    U5 = predefect_frame(5)
    U7 = predefect_frame(7)
    X5 = sp.simplify(O5 * U5)
    X7 = sp.simplify(O7 * U7)
    assert C5 * U5 == U7
    assert transition * X5 == X7
    assert X5.rank() == 4
    packet_ranks = [X5[2 * j:2 * j + 2, :].rank() for j in range(5)]
    assert packet_ranks == [2, 2, 2, 2, 2]
    central = X5[:2, :]
    expected_central = sp.Matrix([
        [
            sp.Rational(-28053101940004306139784432173867,
                        518809009421747630940354000),
            sp.Rational(-273228090345600720281413720187,
                        518809009421747630940354000),
            sp.Rational(-52860350167641212387744114447,
                        43234084118478969245029500),
            sp.Rational(-1335999935908257140578, 96793685196082875),
        ],
        [
            sp.Rational(-143815924132210732930634669245673,
                        295432908142939623174368250),
            sp.Rational(-1402445487514353822556217846753,
                        295432908142939623174368250),
            sp.Rational(-542664689411440887615728408176,
                        49238818023823270529061375),
            sp.Rational(-54849267928558899685166, 440949010337710875),
        ],
    ])
    assert central == expected_central
    gram = sp.factor((central * central.T).det())
    assert gram > 0

    # Record a compact exact initial-value certificate: primitive integer
    # representatives of all five 2 x 4 packet rows.
    primitive_rows = []
    for row in range(10):
        values = list(X5[row, :])
        denominator = sp.ilcm(*[value.q for value in values])
        integers = [int(value * denominator) for value in values]
        content = sp.igcd(*integers)
        primitive_rows.append(tuple(value // content for value in integers))

    checksums = {
        prime: sum(
            (row + 1) * (column + 1) * primitive_rows[row][column]
            for row in range(10) for column in range(4)
        ) % prime
        for prime in (1000003, 1000033)
    }
    assert checksums == {1000003: 470651, 1000033: 683395}

    print({
        "parameter_step": "B=5 -> 7",
        "prefix_ranks_h_1_through_6": ranks,
        "short_prefix_next_hidden_ranks": hidden_ranks,
        "state_shape": X5.shape,
        "transition_shape": transition.shape,
        "transition_companion_shift": True,
        "actual_initial_first_packet_primitive_rows": primitive_rows[:2],
        "actual_initial_all_rows_checksums": checksums,
        "actual_packet_ranks": packet_ranks,
        "actual_central_gram_positive": True,
        "all_B_observability_proved": False,
        "all_B_central_nonvanishing_proved": False,
        "T2_CENTRAL_FIVE_PACKET_OBSERVABILITY": "PASS",
    })


if __name__ == "__main__":
    main()
